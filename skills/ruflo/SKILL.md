---
name: ruflo
description: Ruflo (antigo Claude Flow), orquestrador de enxames de agentes para Claude Code e Codex, instalado sob demanda. Use SÓ quando o usuário citar "ruflo", "claude flow", "enxame/swarm de agentes" ou "hive-mind" pelo nome, sempre dentro de UMA pasta de projeto de software. Nunca ligar no home, nas rotinas da clínica ou no edvid.
---

# Ruflo sob demanda

Instalado em 2026-11-17, versão 3.77.2, numa pasta isolada:

- Pacote: `~/.local/share/ruflo` (npm local, ~1,2 GB com dependências)
- Comando: `~/.local/bin/ruflo` (link para `node_modules/.bin/ruflo`)
- Origem: github.com/ruvnet/ruflo (MIT)

**Nada dele roda sozinho.** Não há MCP global, hook, daemon nem plugin registrado. Ele só existe
dentro do projeto em que for ligado. Isso é proposital: o usuário já tem hooks, memória
(claude-mem, Segundo Cérebro, memória nativa), graphify, task-observer e 15 grupos de agentes;
um segundo sistema de hooks e memória rodando em tudo disputaria com eles e pesaria no Mac.

## Ligar num projeto

1. Confirmar a pasta do projeto (repositório de software). **Nunca** `~`, `~/.agents/skills/*`,
   `~/Documents/Gestao-Clinica` nem pastas de vídeo.
2. **Caminho padrão: só MCP**, sem arquivos no projeto e sem tocar em nada global:
   `claude mcp add --scope project ruflo -- ~/.local/bin/ruflo mcp start`.
3. **`ruflo init` só se ele pedir o pacote completo.** Testado em 2026-11-17: além de gravar
   `.claude/`, `.claude-flow/`, `.swarm/`, `.mcp.json` e `CLAUDE.md` no projeto, ele **acrescenta um
   bloco "Ruflo Integration" no `~/.claude/CLAUDE.md` GLOBAL**, registra o marketplace `ruflo` e
   instala 3 plugins (ruflo-swarm, ruflo-mods, ruflo-console) no escopo do projeto, e cria
   `~/.claude-flow/`. Então: copiar `~/.claude/CLAUDE.md` antes, rodar o `init`, e logo depois tirar
   o bloco global (o resto pode ficar só no projeto). Conferir com `git status` o que foi criado.
4. Abrir uma sessão do Claude Code nessa pasta e pedir a tarefa citando o ruflo
   ("use um swarm do ruflo para...").
5. Diagnóstico: `ruflo doctor` e `ruflo status`. Os mods dele exigem Claude Code 2.1.277+.

## Desligar

Na pasta do projeto: `claude mcp remove --scope project ruflo`. Se rodou o `init`: apagar o que
ele criou (ver `git status`), `claude plugin uninstall <plugin>@ruflo --scope project` para os três
plugins, `claude plugin marketplace remove ruflo`, `rm -rf ~/.claude/plugins/cache/ruflo ~/.claude-flow`
e conferir `grep -i ruflo ~/.claude/CLAUDE.md` (deve dar vazio). Conferir que `ruflo daemon` não ficou rodando
(`ruflo daemon status`; parar com `ruflo daemon stop`).

## Atualizar ou remover

- Atualizar: `cd ~/.local/share/ruflo && npm install ruflo@<versão>`; ler o diff dos scripts de
  instalação (`npm install-scripts ls`) antes de aprovar algum novo.
- Scripts aprovados na instalação: `better-sqlite3` (compila o SQLite), `protobufjs` e
  `@claude-flow/cli` (o postinstall só ajusta arquivos internos do `agentdb`; lido antes).
- Remover tudo: `rm -rf ~/.local/share/ruflo ~/.local/bin/ruflo`.

## Plugin oficial

O caminho por plugin (`/plugin install ruflo-core@ruflo`) exige Claude Code 2.1.287 ou mais
novo. Mesmo quando a versão permitir, não instalar como plugin global sem pedido: plugin vale
para toda sessão, e aí volta o conflito de hooks e memória.
