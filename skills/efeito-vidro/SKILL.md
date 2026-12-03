---
name: efeito-vidro
description: Aplica o efeito vidro (glassmorphism, liquid glass, vidro fosco) em sites e apps. Use SEMPRE que for criar ou reformar a interface de qualquer site, página, painel ou app, mesmo sem o usuário citar vidro, e quando ele pedir "efeito vidro", "glass", "liquid glass", "GlassView" ou "expo-glass-effect". Web com CSS pronto; Expo/React Native com expo-glass-effect, expo-blur e expo-glass-tabs.
---

# Efeito vidro

Skill interna. Regra do usuário (2026-11-06): todo app ou site criado ou reformado usa este efeito, sem ele precisar pedir. Não manda refazer projeto pronto sem pedido.

## Escolha o caminho

| Onde | Use | Resultado |
|---|---|---|
| Site, painel, HTML, React web | `assets/efeito-vidro.css` | Vidro fosco com brilho na borda |
| App Expo, cartão, barra, modal | `assets/VidroCard.tsx` | Vidro líquido nativo no iOS 26+; desfoque nos demais |
| App com Expo Router, barra inferior | `expo-glass-tabs` | Barra flutuante que encolhe ao rolar |
| Projeto que já tem vidro próprio | A receita do projeto | Não importar este kit |

Já têm vidro próprio: painel da clínica (`.vidro`, em `Gestao-Clinica/site/DESIGN-SYSTEM.md`) e edvid (`.glass`, em `assets/preview/app.css`). Antes de importar, procure `backdrop-filter`, `GlassView` ou `BlurView` no projeto.

## Web

Copie `assets/efeito-vidro.css` para o projeto e aplique a classe:

```html
<link rel="stylesheet" href="efeito-vidro.css">
<div class="efeito-vidro efeito-vidro--liquido">...</div>
```

Variantes: `--claro`, `--liquido`, `--pilula`. Ajuste por variável: `--ev-fundo`, `--ev-borda`, `--ev-desfoque`, `--ev-saturacao`, `--ev-raio`, `--ev-solido`. Use a cor de destaque do projeto em `--ev-fundo`, sem trocar a identidade visual.

O CSS já entrega painel sólido a quem não tem desfoque ou pediu menos transparência no sistema.

Limite: refração real não existe na web de forma confiável entre navegadores. O kit imita o vidro líquido com brilho e reflexo.

Demonstração: `assets/demo.html`, servida pela configuração `efeito-vidro` do `~/.claude/launch.json` (porta 8795, abrir `/demo.html`). Aberta como arquivo solto na prévia do app, ela vira cópia estática e perde o CSS.

## Expo / React Native

Os pacotes entram em cada projeto, não existe instalação global.

```bash
npx expo install expo-glass-effect expo-blur
```

Copie `assets/VidroCard.tsx` para o projeto. Vários vidros próximos: envolva em `GlassContainer` com `spacing`, para fundirem como no iOS.

Barra inferior com Expo Router:

```bash
npx expo install expo-glass-tabs expo-blur expo-glass-effect expo-haptics expo-symbols react-native-gesture-handler react-native-reanimated react-native-safe-area-context react-native-screens
```

Envolva a raiz em `GestureHandlerRootView`. Uso completo no README de `davidmokos/expo-glass-tabs`.

Armadilhas:
- `GlassView` fora do iOS é uma `View` comum, sem vidro. Por isso não use direto: `VidroCard` cai no `BlurView`.
- Vidro nativo só aparece em build com iOS 26+.
- `expo-glass-effect` abaixo de 58.0.5 perde o vidro quando o pai faz fade depois de uma view desmontar (issue expo/expo#51575, corrigida no PR #52000). Em SDK antigo, evite fade no pai do `GlassView`.

## Onde não usar

- Bloco de leitura longa, tabela densa, formulário clínico: fundo sólido. Vidro vai em barra, menu, cartão de destaque, modal e pílula.
- Vidro dentro de vidro: na web o interno não desfoca o fundo real da página.
- Fundo liso: não há o que desfocar, o efeito some. Precisa de imagem, gradiente ou conteúdo atrás.
- Listas longas com um desfoque por item: pesa, sobretudo em Android e celular fraco.

## O que não instalar

- `zkerkeb/expo-glass-ui-login-form`: app de exemplo, sem arquivo de licença, em SDK 53. Sirva-se só da ideia visual, sem copiar código.
- `expo/expo` inteiro: o que interessa é só o pacote `expo-glass-effect`.

## Antes de entregar

1. Projeto já tinha vidro próprio? Então a receita dele foi mantida.
2. Texto sobre o vidro continua legível no ponto mais claro e no mais escuro do fundo (contraste 4,5:1).
3. Web: `getComputedStyle(el).backdropFilter` diferente de `none`, conferido no navegador.
4. Expo: `npx expo export -p ios`, `-p android` e `-p web` compilam. Sem Xcode, diga que o vidro nativo não foi visto rodando.
