---
name: voicestudio
description: Gera locução e narração em português neste Mac com o VoiceStudio, sem nuvem e sem conta, e abre o app dele. Use quando o usuário pedir locução, narração, voz gerada, texto em áudio, TTS, audiolivro, áudio de um roteiro, "VoiceStudio", ou clonar uma voz, dentro ou fora de uma edição de vídeo. Numa edição, o edvid chama esta skill pelo helpers/voiceover.py. Não use para transcrever vídeo do edvid nem para limpar áudio: isso já existe no edvid.
---

# VoiceStudio

Estúdio de voz local (v0.5.7, AGPL-3.0). Backend em `~/Developer/voicestudio`, fixado na tag `v0.5.7`; app em `/Applications/VoiceStudio.app`. Escuta só em `127.0.0.1:3900`, sem autenticação, e fica desligado até alguém pedir.

## Uso

```bash
python3 ~/.agents/skills/voicestudio/scripts/vs.py say "Texto da locução." -o ~/Downloads/locucao.wav
```

```bash
python3 ~/.agents/skills/voicestudio/scripts/vs.py say --file roteiro.txt -o locucao.wav --voice pm_alex --stop-after
```

```bash
python3 ~/.agents/skills/voicestudio/scripts/vs.py voices
```

```bash
python3 ~/.agents/skills/voicestudio/scripts/vs.py status
```

```bash
python3 ~/.agents/skills/voicestudio/scripts/vs.py open
```

```bash
python3 ~/.agents/skills/voicestudio/scripts/vs.py stop
```

- `say` liga o backend sozinho, divide texto longo em frases e junta tudo num arquivo só. Ligar leva cerca de 15 s; depois disso, a geração costuma levar menos que a duração do áudio. A saída é WAV mono 24 kHz; outra extensão em `-o` passa pelo ffmpeg.
- Vozes em pt-BR: `pf_dora` (feminina, padrão), `pm_alex` e `pm_santa` (masculinas). Outra língua: `--lang`.
- Ao terminar, rodar `stop` ou usar `--stop-after`: o backend ocupa memória. `stop` só desliga o que o próprio script ligou.
- Antes de entregar, conferir o áudio: duração plausível e o texto de volta pela transcrição (`POST /v1/audio/transcriptions`, modelo `whisper-1`).
- Para outros recursos (dublagem, audiolivro, design de voz), usar o app ou o esquema em `http://127.0.0.1:3900/openapi.json`. O MCP fica em `/mcp`; não está registrado em nenhum agente.

## Regras

1. **A voz do Dr. Geovane é dado de identidade.** Clonar só com o sim dele para aquele uso, e nunca mandar amostra a serviço externo. Voz de outra pessoa, nem com o sim dele sem a autorização dela.
2. **Modelo padrão do projeto é não comercial.** O OmniVoice (`k2-fsa/OmniVoice`) é CC-BY-NC, assim como OmniVoice-GGUF, NLLB (tradução) e Llama-OuteTTS. O conteúdo dele divulga a clínica, então não usar esses modelos em material publicado. O script pede sempre o Kokoro (Apache-2.0), mesmo com o app aberto em outro motor; o app pode oferecer os outros, então conferir a licença na tela de modelos antes de baixar.
3. **Modelo novo é pergunta.** Baixar só depois de dizer o tamanho e a licença. O disco está apertado.
4. **Conta, chave ou plano pago: não.** Pro e Cloud são opcionais e nada aqui precisa deles. Analytics fica desligado.
5. **Todo áudio gerado leva marca d'água inaudível** (AudioSeal), ligada de fábrica. Não desligar sem pedido dele.

## Clonagem

Não testada nesta instalação. No Mac, o modelo clonador do Kokoro (`csm`, via MLX) só fala inglês. Para português, os candidatos são VoxCPM2 e CosyVoice 3, ambos Apache-2.0 na origem e ainda não baixados. Escolher com ele, dizer o tamanho, baixar pelo app e testar antes de prometer resultado.

## Abrir o app

Abrir sempre com `vs.py open`, que liga o backend antes. Aberto pelo ícone com o backend desligado, o app começa sozinho a montar um segundo ambiente Python (visto em 06/11, interrompido em 106 MB). Se isso acontecer, fechar o app, apagar `~/Library/Application Support/VoiceStudio/runtime` e abrir de novo pelo script.

## O que já existe e não se repete

- Transcrição de vídeo: `transcribe.py` e `parakeet.py` do edvid. O VoiceStudio também transcreve, mas o fluxo de edição continua neles.
- Limpeza de voz e separação: `audio_clean.py` do edvid.
- Voz na nuvem do Higgsfield: é paga e sobe o áudio. Usar só se ele pedir.
- O novo aqui é a locução local em pt-BR, e a clonagem local quando ele quiser.

## Reinstalar ou atualizar

```bash
git clone --depth 1 --branch v0.5.7 https://github.com/debpalash/voicestudio.git ~/Developer/voicestudio
```

```bash
cd ~/Developer/voicestudio && uv sync --frozen --no-dev --python 3.11
```

Ao trocar de versão: ler o changelog e conferir a licença dos modelos de novo, baixar o DMG da mesma tag, comparar com `SHA256SUMS.txt` e confirmar com `spctl -a -vv -t exec` que segue notarizado. Não remover a quarentena do macOS para abrir o app. Logs em `~/Developer/voicestudio-logs/backend.log`; dados em `~/Library/Application Support/OmniVoice`.
