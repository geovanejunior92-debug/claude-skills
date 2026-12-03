#!/usr/bin/env python3
"""Controle do VoiceStudio local: liga, desliga, lista vozes e gera locução.

    vs.py status
    vs.py start [--engine mlx-audio] [--model kokoro]
    vs.py stop
    vs.py voices
    vs.py say "texto" -o saida.wav [--voice pf_dora] [--lang pt-BR] [--speed 1.0]
    vs.py say --file roteiro.txt -o saida.wav [--stop-after]
    vs.py open

Só biblioteca padrão: fala HTTP com o backend em 127.0.0.1, sem importar nada do
VoiceStudio (a licença AGPL dele fica do outro lado do protocolo). O padrão é o
Kokoro via MLX, Apache-2.0. O modelo padrão do próprio VoiceStudio (OmniVoice) é
de uso não comercial e só carrega se alguém passar --engine de propósito.

Exit codes: 0 ok; 1 erro de uso ou de geração; 2 backend não instalado ou não subiu.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(os.environ.get("VOICESTUDIO_DIR", Path.home() / "Developer/voicestudio"))
LOG_DIR = Path.home() / "Developer/voicestudio-logs"
PORT = int(os.environ.get("OMNIVOICE_PORT", "3900"))
BASE = f"http://127.0.0.1:{PORT}"
PID_FILE = LOG_DIR / "backend.pid"
DEFAULT_ENGINE = "mlx-audio"
DEFAULT_MODEL = "kokoro"
DEFAULT_VOICE = "pf_dora"
KOKORO_PT = {"pf_dora": "feminina", "pm_alex": "masculina", "pm_santa": "masculina"}
MAX_CHUNK = 400  # o Kokoro via MLX avisa que trunca texto longo; dividir antes
GAP_S = 0.25
START_TIMEOUT_S = 180
REQUEST_TIMEOUT_S = 900


def _get(path: str, timeout: float = 5.0) -> tuple[int, bytes]:
    try:
        with urllib.request.urlopen(BASE + path, timeout=timeout) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()
    except (urllib.error.URLError, OSError):
        return 0, b""


def is_up() -> bool:
    return _get("/health")[0] == 200


def start(engine: str = DEFAULT_ENGINE, model: str = DEFAULT_MODEL) -> bool:
    """Sobe o backend se estiver desligado. Devolve True se esta chamada subiu."""
    if is_up():
        return False
    python = ROOT / ".venv/bin/python"
    if not python.exists():
        sys.exit(f"VoiceStudio não instalado em {ROOT}. Ver SKILL.md, seção Reinstalar.")
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    env = {
        **os.environ,
        "OMNIVOICE_TTS_BACKEND": engine,
        "OMNIVOICE_MLX_AUDIO_MODEL": model,
        "OMNIVOICE_BIND_HOST": "127.0.0.1",
        "OMNIVOICE_PORT": str(PORT),
    }
    log = open(LOG_DIR / "backend.log", "ab")
    proc = subprocess.Popen(
        [str(python), "-m", "uvicorn", "main:app", "--app-dir", "backend",
         "--host", "127.0.0.1", "--port", str(PORT)],
        cwd=ROOT, env=env, stdout=log, stderr=log, start_new_session=True,
    )
    PID_FILE.write_text(str(proc.pid))
    deadline = time.time() + START_TIMEOUT_S
    while time.time() < deadline:
        if is_up():
            return True
        if proc.poll() is not None:
            break
        time.sleep(1)
    print(f"Backend não subiu. Log: {LOG_DIR / 'backend.log'}", file=sys.stderr)
    sys.exit(2)


def stop() -> bool:
    """Desliga só o backend que este script subiu; o do app fica com o app."""
    if not PID_FILE.exists():
        return False
    pid = int(PID_FILE.read_text().strip() or 0)
    PID_FILE.unlink()
    try:
        os.killpg(pid, signal.SIGTERM)
    except (ProcessLookupError, PermissionError):
        return False
    for _ in range(30):
        if not is_up():
            break
        time.sleep(0.5)
    return True


def split_text(text: str, limit: int = MAX_CHUNK) -> list[str]:
    """Divide em frases sem passar do limite; frase gigante quebra na vírgula."""
    text = re.sub(r"\s+", " ", text).strip()
    pieces: list[str] = []
    for sentence in re.split(r"(?<=[.!?…])\s+", text):
        if len(sentence) <= limit:
            pieces.append(sentence)
            continue
        current = ""
        for part in re.split(r"(?<=[,;:])\s+|\s+", sentence):
            if current and len(current) + len(part) + 1 > limit:
                pieces.append(current)
                current = part
            else:
                current = f"{current} {part}".strip()
        if current:
            pieces.append(current)
    chunks: list[str] = []
    for piece in pieces:
        if chunks and len(chunks[-1]) + len(piece) + 1 <= limit:
            chunks[-1] += " " + piece
        elif piece:
            chunks.append(piece)
    return chunks


def duration(path: Path) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(path)],
        capture_output=True, text=True,
    )
    try:
        return float(out.stdout.strip())
    except ValueError:
        return 0.0


def synth(text: str, out: Path, voice: str, lang: str, speed: float) -> None:
    body = json.dumps({
        "model": DEFAULT_ENGINE, "voice": voice, "input": text, "language": lang,
        "speed": speed, "response_format": "wav",
    }).encode()
    req = urllib.request.Request(
        BASE + "/v1/audio/speech", data=body,
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT_S) as r:
            out.write_bytes(r.read())
    except urllib.error.HTTPError as e:
        sys.exit(f"Geração falhou (HTTP {e.code}): {e.read()[:600].decode(errors='replace')}")
    except (urllib.error.URLError, OSError) as e:
        sys.exit(f"Geração falhou: {e}")
    if duration(out) <= 0:
        sys.exit("A resposta não é um áudio válido.")


def say(text: str, out: Path, voice: str, lang: str, speed: float) -> float:
    chunks = split_text(text)
    if not chunks:
        sys.exit("Texto vazio.")
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        parts = []
        for i, chunk in enumerate(chunks):
            part = Path(tmp) / f"{i:04d}.wav"
            synth(chunk, part, voice, lang, speed)
            parts.append(part)
        if len(parts) == 1:
            joined = parts[0]
        else:
            joined = Path(tmp) / "junto.wav"
            inputs = [a for p in parts for a in ("-i", str(p))]
            pads = "".join(
                f"[{i}:a]apad=pad_dur={GAP_S if i < len(parts) - 1 else 0}[a{i}];"
                for i in range(len(parts))
            )
            labels = "".join(f"[a{i}]" for i in range(len(parts)))
            subprocess.run(
                ["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex",
                 f"{pads}{labels}concat=n={len(parts)}:v=0:a=1[o]", "-map", "[o]",
                 str(joined)],
                check=True,
            )
        if out.suffix.lower() == ".wav":
            shutil.copyfile(joined, out)
        else:
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(joined), str(out)], check=True)
    return duration(out)


def voices() -> None:
    print("Kokoro em português do Brasil:")
    for voice, kind in KOKORO_PT.items():
        print(f"  {voice}  {kind}")
    status, raw = _get("/v1/audio/voices", timeout=15)
    if status != 200:
        print("Backend desligado: perfis salvos não listados.")
        return
    saved = [v for v in json.loads(raw)["voices"] if v.get("type") != "openai_alias"]
    print("Perfis salvos:")
    for v in saved:
        print(f"  {v['id']}  {v.get('name', '')}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status")
    p = sub.add_parser("start")
    p.add_argument("--engine", default=DEFAULT_ENGINE)
    p.add_argument("--model", default=DEFAULT_MODEL)
    sub.add_parser("stop")
    sub.add_parser("voices")
    sub.add_parser("open")
    p = sub.add_parser("say")
    p.add_argument("text", nargs="?")
    p.add_argument("--file", type=Path)
    p.add_argument("-o", "--out", type=Path, required=True)
    p.add_argument("--voice", default=DEFAULT_VOICE)
    p.add_argument("--lang", default="pt-BR")
    p.add_argument("--speed", type=float, default=1.0)
    p.add_argument("--stop-after", action="store_true",
                   help="desliga no fim se foi esta chamada que ligou")
    args = ap.parse_args()

    if args.cmd == "status":
        code, raw = _get("/health")
        print(raw.decode() if code == 200 else "desligado")
        return 0 if code == 200 else 2
    if args.cmd == "start":
        started = start(args.engine, args.model)
        print(("ligado agora" if started else "já estava ligado") + f": {BASE}")
        return 0
    if args.cmd == "stop":
        print("desligado" if stop() else "nada para desligar (não foi ligado por este script)")
        return 0
    if args.cmd == "voices":
        voices()
        return 0
    if args.cmd == "open":
        start()
        if not Path("/Applications/VoiceStudio.app").exists():
            print("App não instalado em /Applications.", file=sys.stderr)
            return 2
        subprocess.run(["open", "-a", "VoiceStudio"], check=True)
        print(f"App aberto, usando o backend em {BASE}")
        return 0

    if bool(args.text) == bool(args.file):
        print("Passe o texto OU --file.", file=sys.stderr)
        return 1
    text = args.file.read_text(encoding="utf-8") if args.file else args.text
    started = start()
    took = time.time()
    try:
        length = say(text, args.out, args.voice, args.lang, args.speed)
    finally:
        if args.stop_after and started:
            stop()
    print(f"{args.out} | {length:.2f} s de áudio | gerado em {time.time() - took:.1f} s | voz {args.voice}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
