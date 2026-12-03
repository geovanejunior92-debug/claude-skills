# claude-skills

As 127 skills que rodam no meu Claude Code e no Codex a partir da mesma pasta. Uma skill aqui é um `SKILL.md` com instruções em linguagem natural, às vezes acompanhado de scripts, referências e templates. O agente lê a descrição, decide que aquela skill serve pro pedido, e segue o arquivo em vez de improvisar.

Não é biblioteca nem framework: é conhecimento operacional versionado. O valor está no que cada `SKILL.md` decidiu *não* deixar a critério do modelo.

## Como usar

```bash
git clone https://github.com/geovanejunior92-debug/claude-skills.git
```

Depois ligue a pasta nos dois agentes por symlink, sem copiar — cópia duplicada quebra o compartilhamento em silêncio:

```bash
for s in claude-skills/skills/*/; do
  n=$(basename "$s")
  ln -sfn "$(cd "$s" && pwd)" ~/.claude/skills/$n
  ln -sfn "$(cd "$s" && pwd)" ~/.codex/skills/$n
done
```

Claude Code e Codex passam a enxergar as mesmas skills. Editar sempre pelo caminho da fonte.

## Estrutura

```
skills/<nome>/SKILL.md         instruções — o arquivo que o agente lê
skills/<nome>/scripts/         código executável, quando a skill precisa rodar algo
skills/<nome>/references/      material de consulta carregado sob demanda
skills/<nome>/assets/          templates, fontes, exemplos
```

## Catálogo

### Vídeo e mídia (18)

| Skill | O que faz |
|---|---|
| [`video`](skills/video/) | When the user wants to create, generate, or produce video content using AI tools or programmatic frameworks. Also use when the user mentions 'video… |
| [`image`](skills/image/) | When the user wants to create, generate, edit, or optimize images for marketing — blog heroes, social graphics, product mockups, profile banners, l… |
| [`talking-head-recut`](skills/talking-head-recut/) | Package an existing talking-head / interview / podcast video with timed, designed GRAPHIC OVERLAY cards — kinetic titles, lower-thirds, data callou… |
| [`slides`](skills/slides/) | Create strategic HTML presentations with Chart.js, design tokens, responsive layouts, copywriting formulas, and contextual slide strategies. |
| [`banner-design`](skills/banner-design/) | Design banners for social media, ads, website heroes, creative assets, and print. Multiple art direction options with optional generated or supplie… |
| [`remotion-best-practices`](skills/remotion-best-practices/) | Router for all Remotion skills |
| [`remotion-captions`](skills/remotion-captions/) | Transcribing, displaying and animating captions |
| [`remotion-create`](skills/remotion-create/) | Create a new Remotion video |
| [`remotion-docs`](skills/remotion-docs/) | Search Remotion documentation |
| [`remotion-interactivity`](skills/remotion-interactivity/) | Structure Remotion markup for interactivity |
| [`remotion-maps`](skills/remotion-maps/) | Remotion Map animation knowledge |
| [`remotion-markup`](skills/remotion-markup/) | Content, animation and effects best practices |
| [`remotion-multimedia`](skills/remotion-multimedia/) | Interacting with Mediabunny |
| [`remotion-render`](skills/remotion-render/) | Export a Remotion video |
| [`remotion-saas`](skills/remotion-saas/) | Build an app with Remotion |
| [`remotion-studio`](skills/remotion-studio/) | Preview a Remotion video |
| [`remotion-upgrade`](skills/remotion-upgrade/) | Upgrade Remotion, and related packages |
| [`voicestudio`](skills/voicestudio/) | Locução e narração em português geradas no próprio Mac, sem nuvem e sem conta |

### Marketing, vendas e conteúdo (49)

| Skill | O que faz |
|---|---|
| [`ab-testing`](skills/ab-testing/) | When the user wants to plan, design, or implement an A/B test or experiment, or build a growth experimentation program. Also use when the user ment… |
| [`ad-creative`](skills/ad-creative/) | When the user wants to generate, iterate, or scale ad creative — headlines, descriptions, primary text, or full ad variations — for any paid advert… |
| [`ads`](skills/ads/) | When the user wants help with paid advertising campaigns on Google Ads, Meta (Facebook/Instagram), LinkedIn, Twitter/X, or other ad platforms. Also… |
| [`ai-seo`](skills/ai-seo/) | When the user wants to optimize content for AI search engines, get cited by LLMs, or appear in AI-generated answers. Also use when the user mention… |
| [`analytics`](skills/analytics/) | When the user wants to set up, improve, or audit analytics tracking and measurement. Also use when the user mentions "set up tracking," "GA4," "Goo… |
| [`aso`](skills/aso/) | When the user wants to audit or optimize an App Store or Google Play listing. Also use when the user mentions 'ASO audit,' 'app store optimization,… |
| [`attribution`](skills/attribution/) | When the user wants to figure out which marketing actually drives conversions and revenue, choose or interpret an attribution model, or reconcile c… |
| [`brand`](skills/brand/) | Brand voice, visual identity, messaging frameworks, asset management, brand consistency. Activate for branded content, tone of voice, marketing ass… |
| [`churn-prevention`](skills/churn-prevention/) | When the user wants to reduce churn, build cancellation flows, set up save offers, recover failed payments, or implement retention strategies. Also… |
| [`co-marketing`](skills/co-marketing/) | When the user wants to find co-marketing partners, plan joint campaigns, or brainstorm partnership opportunities. Use when the user says 'co-market… |
| [`cold-email`](skills/cold-email/) | Write B2B cold emails and follow-up sequences that get replies. Use when the user wants to write cold outreach emails, prospecting emails, cold ema… |
| [`community-marketing`](skills/community-marketing/) | Build and leverage online communities to drive product growth and brand loyalty. Use when the user wants to create a community strategy, grow a Dis… |
| [`competitor-profiling`](skills/competitor-profiling/) | When the user wants to research, profile, or analyze competitors from their URLs. Also use when the user mentions 'competitor profile,' 'competitor… |
| [`competitors`](skills/competitors/) | When the user wants to create competitor comparison or alternative pages for SEO and sales enablement. Also use when the user mentions 'alternative… |
| [`content-strategy`](skills/content-strategy/) | When the user wants to plan a content strategy, decide what content to create, or figure out what topics to cover. Also use when the user mentions… |
| [`copy-editing`](skills/copy-editing/) | When the user wants to edit, review, or improve existing marketing copy, or refresh outdated content. Also use when the user mentions 'edit this co… |
| [`copywriting`](skills/copywriting/) | When the user wants to write, rewrite, or improve marketing copy for any page — including homepage, landing pages, pricing pages, feature pages, ab… |
| [`cro`](skills/cro/) | When the user wants to optimize, improve, or increase conversions on any marketing page or form — including homepage, landing pages, pricing pages,… |
| [`customer-research`](skills/customer-research/) | When the user wants to conduct, analyze, or synthesize customer research. Use when the user mentions "customer research," "ICP research," "talk to… |
| [`directory-submissions`](skills/directory-submissions/) | When the user wants to submit their product to startup, SaaS, AI, agent, MCP, no-code, or review directories for backlinks, domain rating, and disc… |
| [`emails`](skills/emails/) | When the user wants to create or optimize an email sequence, drip campaign, automated email flow, or lifecycle email program. Also use when the use… |
| [`events`](skills/events/) | When the user wants to plan, run, sponsor, speak at, or get pipeline from events — webinars, conferences, trade shows, meetups, dinners, workshops,… |
| [`free-tools`](skills/free-tools/) | When the user wants to plan, evaluate, or build a free tool for marketing purposes — lead generation, SEO value, or brand awareness. Also use when… |
| [`influencer-marketing`](skills/influencer-marketing/) | When the user wants to run influencer, creator, or ambassador partnerships to promote their product — finding and vetting partners, structuring dea… |
| [`launch`](skills/launch/) | When the user wants to plan a product launch, feature announcement, or release strategy. Also use when the user mentions 'launch,' 'Product Hunt,'… |
| [`lead-magnets`](skills/lead-magnets/) | When the user wants to create, plan, or optimize a lead magnet for email capture or lead generation. Also use when the user mentions "lead magnet,"… |
| [`marketing-council`](skills/marketing-council/) | When the user wants multiple expert perspectives on a marketing question — a simulated board of advisors staffed by legendary marketers (Seth Godin… |
| [`marketing-ideas`](skills/marketing-ideas/) | When the user needs marketing ideas, inspiration, or strategies for their SaaS or software product. Also use when the user asks for 'marketing idea… |
| [`marketing-loops`](skills/marketing-loops/) | When the user wants to set up a recurring, self-running marketing workflow — a repeatable loop an AI agent runs on a cadence (weekly, daily, on a t… |
| [`marketing-plan`](skills/marketing-plan/) | When the user needs a comprehensive marketing plan for a client, a company they advise, or their own product. Also use when the user mentions "mark… |
| [`marketing-psychology`](skills/marketing-psychology/) | When the user wants to apply psychological principles, mental models, or behavioral science to marketing. Also use when the user mentions 'psycholo… |
| [`offers`](skills/offers/) | When the user wants to design, construct, or improve an offer — the thing they actually sell — including value framing, bonus stacking, guarantee d… |
| [`onboarding`](skills/onboarding/) | When the user wants to optimize post-signup onboarding, user activation, first-run experience, or time-to-value. Also use when the user mentions "o… |
| [`paywalls`](skills/paywalls/) | When the user wants to create or optimize in-app paywalls, upgrade screens, upsell modals, or feature gates. Also use when the user mentions "paywa… |
| [`popups`](skills/popups/) | When the user wants to create or optimize popups, modals, overlays, slide-ins, or banners for conversion purposes. Also use when the user mentions… |
| [`pricing`](skills/pricing/) | When the user wants help with pricing decisions, packaging, or monetization strategy. Also use when the user mentions 'pricing,' 'pricing tiers,' '… |
| [`product-marketing`](skills/product-marketing/) | When the user wants to create or update their product marketing context document. Also use when the user mentions 'product context,' 'marketing con… |
| [`programmatic-seo`](skills/programmatic-seo/) | When the user wants to create SEO-driven pages at scale using templates and data. Also use when the user mentions "programmatic SEO," "template pag… |
| [`prospecting`](skills/prospecting/) | When the user wants to find, qualify, and build a list of prospects to reach out to — across B2B SaaS, general B2B, or local small businesses. Also… |
| [`public-relations`](skills/public-relations/) | When the user wants help with public relations, earned media, press coverage, journalist outreach, or media strategy (not pull requests). Also use… |
| [`referrals`](skills/referrals/) | When the user wants to create, optimize, or analyze a referral program, affiliate program, or word-of-mouth strategy. Also use when the user mentio… |
| [`revops`](skills/revops/) | When the user wants help with revenue operations, lead lifecycle management, or marketing-to-sales handoff processes. Also use when the user mentio… |
| [`sales-enablement`](skills/sales-enablement/) | When the user wants to create sales collateral, pitch decks, one-pagers, objection handling docs, or demo scripts. Also use when the user mentions… |
| [`schema`](skills/schema/) | When the user wants to add, fix, or optimize schema markup and structured data on their site. Also use when the user mentions "schema markup," "str… |
| [`seo-audit`](skills/seo-audit/) | When the user wants to audit, review, or diagnose SEO issues on their site. Also use when the user mentions "SEO audit," "technical SEO," "why am I… |
| [`signup`](skills/signup/) | When the user wants to optimize signup, registration, account creation, or trial activation flows. Also use when the user mentions "signup conversi… |
| [`site-architecture`](skills/site-architecture/) | When the user wants to plan, map, or restructure their website's page hierarchy, navigation, URL structure, or internal linking. Also use when the… |
| [`sms`](skills/sms/) | When the user wants to plan, build, or optimize SMS or MMS marketing — including welcome flows, abandoned cart texts, post-purchase, win-back, prom… |
| [`social`](skills/social/) | When the user wants help creating, scheduling, or optimizing social media content for LinkedIn, Twitter/X, Instagram, TikTok, Facebook, or other pl… |

### Escrita (5)

| Skill | O que faz |
|---|---|
| [`humanizer`](skills/humanizer/) | | |
| [`writing-guidelines`](skills/writing-guidelines/) | Review docs/prose for Writing Guidelines compliance. Use when asked to "review my docs", "check writing style", "audit prose", "review docs voice a… |
| [`writing-plans`](skills/writing-plans/) | Use when you have a spec or requirements for a multi-step task, before touching code |
| [`writing-skills`](skills/writing-skills/) | Use when creating new skills, editing existing skills, or verifying skills work before deployment |
| [`impeccable`](skills/impeccable/) | Use when the user wants to design, redesign, shape, critique, audit, polish, clarify, distill, harden, optimize, adapt, animate, colorize, extract,… |

### Design e frontend (9)

| Skill | O que faz |
|---|---|
| [`design`](skills/design/) | Comprehensive design skill: brand identity, design tokens, UI styling, logo generation (55 styles, Gemini or Atlas Cloud AI), corporate identity pr… |
| [`design-system`](skills/design-system/) | Token architecture, component specifications, and slide generation. Three-layer tokens (primitive→semantic→component), CSS variables, spacing/typog… |
| [`frontend-design`](skills/frontend-design/) | Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. Helps with aesthetic direction, typography,… |
| [`ui-styling`](skills/ui-styling/) | Create beautiful, accessible user interfaces with shadcn/ui components (built on Radix UI + Tailwind), Tailwind CSS utility-first styling, and canv… |
| [`ui-ux-pro-max`](skills/ui-ux-pro-max/) | UI/UX design intelligence for web, mobile, and desktop. This skill should be used when designing, building, reviewing, or fixing interfaces, includ… |
| [`web-design-guidelines`](skills/web-design-guidelines/) | Review UI code for Web Interface Guidelines compliance. Use when asked to "review my UI", "check accessibility", "audit design", "review UX", or "c… |
| [`behavioral-design`](skills/behavioral-design/) | Applies behavioral psychology and behavioral economics to product and UX design. Use when a designer, PM, researcher, or design manager wants to di… |
| [`lean-build`](skills/lean-build/) | Build feature work with high overbuilding risk. Use for new behavior, product slices, or integrations where repository reuse, strict scope, and an… |
| [`efeito-vidro`](skills/efeito-vidro/) | Aplica o efeito vidro (glassmorphism, liquid glass) em sites e apps: CSS para a web e componente para Expo |

### Engenharia e processo (25)

| Skill | O que faz |
|---|---|
| [`brainstorming`](skills/brainstorming/) | You MUST use this before any creative work - creating features, building components, adding functionality, or modifying behavior. Explores user int… |
| [`dispatching-parallel-agents`](skills/dispatching-parallel-agents/) | Use when facing 2+ independent tasks that can be worked on without shared state or sequential dependencies |
| [`executing-plans`](skills/executing-plans/) | Use when you have a written implementation plan to execute in a separate session with review checkpoints |
| [`finishing-a-development-branch`](skills/finishing-a-development-branch/) | Use when implementation is complete, all tests pass, and you need to decide how to integrate the work |
| [`investigate-first`](skills/investigate-first/) | Diagnose ambiguous failures before editing. Use for unknown causes, intermittent behavior, performance regressions, or investigations needing evide… |
| [`migration`](skills/migration/) | Implement reversible compatibility-safe transitions. Use for schema, data, API, protocol, configuration, or dependency migrations requiring rollbac… |
| [`receiving-code-review`](skills/receiving-code-review/) | Use when receiving code review feedback, before implementing suggestions, especially if feedback seems unclear or technically questionable - requir… |
| [`requesting-code-review`](skills/requesting-code-review/) | Use when completing tasks, implementing major features, or before merging to verify work meets requirements |
| [`safe-refactor`](skills/safe-refactor/) | Restructure code while preserving behavior. Use for extraction, consolidation, ownership moves, or cleanup where verification must bracket structur… |
| [`subagent-driven-development`](skills/subagent-driven-development/) | Use when executing implementation plans with independent tasks in the current session |
| [`surgical-patch`](skills/surgical-patch/) | Fix bugs and small behavior changes at the narrowest responsible layer. Use when regression proof, preserved surrounding behavior, and task-relevan… |
| [`systematic-debugging`](skills/systematic-debugging/) | Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes |
| [`test-driven-development`](skills/test-driven-development/) | Use when implementing any feature or bugfix, before writing implementation code |
| [`using-git-worktrees`](skills/using-git-worktrees/) | Use when starting feature work that needs isolation from current workspace or before executing implementation plans - ensures an isolated workspace… |
| [`using-superpowers`](skills/using-superpowers/) | Use when starting any conversation - establishes how to find and use skills, requiring skill invocation before ANY response including clarifying qu… |
| [`verification-before-completion`](skills/verification-before-completion/) | Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification commands and confirm… |
| [`verify-and-stop`](skills/verify-and-stop/) | Prove existing work meets acceptance conditions without expanding scope. Use for validation-only tasks, completion checks, focused gate runs, and l… |
| [`deploy-to-vercel`](skills/deploy-to-vercel/) | Deploy applications and websites to Vercel. Use when the user requests deployment actions like "deploy my app", "deploy and give me the link", "pus… |
| [`vercel-cli-with-tokens`](skills/vercel-cli-with-tokens/) | Deploy and manage projects on Vercel using token-based authentication. Use when working with Vercel CLI using access tokens rather than interactive… |
| [`vercel-composition-patterns`](skills/vercel-composition-patterns/) | React Composition Patterns |
| [`vercel-optimize`](skills/vercel-optimize/) | Use for Vercel cost and performance optimization on deployed projects, especially Next.js, SvelteKit, Nuxt, and limited Astro apps. Collect Vercel… |
| [`vercel-react-best-practices`](skills/vercel-react-best-practices/) | React and Next.js performance optimization guidelines from Vercel Engineering. This skill should be used when writing, reviewing, or refactoring Re… |
| [`vercel-react-native-skills`](skills/vercel-react-native-skills/) | React Native Skills |
| [`vercel-react-view-transitions`](skills/vercel-react-view-transitions/) | Guide for implementing smooth, native-feeling animations using React's View Transition API (`<ViewTransition>` component, `addTransitionType`, and… |
| [`ruflo`](skills/ruflo/) | Orquestrador de enxames de agentes (antigo Claude Flow), instalado só sob demanda |

### Economia de token (Caveman) (14)

| Skill | O que faz |
|---|---|
| [`caveman`](skills/caveman/) | > |
| [`caveman-commit`](skills/caveman-commit/) | > |
| [`caveman-compress`](skills/caveman-compress/) | > |
| [`caveman-discover`](skills/caveman-discover/) | > |
| [`caveman-evidence-review`](skills/caveman-evidence-review/) | > |
| [`caveman-explore`](skills/caveman-explore/) | Read-only repository explorer. Use PROACTIVELY for cold-start exploration, broad cross-file localization, or when a direct search has failed and yo… |
| [`caveman-help`](skills/caveman-help/) | > |
| [`caveman-learn`](skills/caveman-learn/) | Close the loop on a Caveman learn report — review the ranked token sinks and apply cost-lowering fixes (trim config, offload recurring context to c… |
| [`caveman-manage`](skills/caveman-manage/) | > |
| [`caveman-optimize`](skills/caveman-optimize/) | > |
| [`caveman-review`](skills/caveman-review/) | > |
| [`caveman-setup`](skills/caveman-setup/) | > |
| [`caveman-stats`](skills/caveman-stats/) | > |
| [`cavecrew`](skills/cavecrew/) | > |

### Meta e ferramentas (7)

| Skill | O que faz |
|---|---|
| [`task-observer`](skills/task-observer/) | > |
| [`find-skills`](skills/find-skills/) | Helps users discover and install agent skills when they ask questions like "how do I do X", "find a skill for X", "is there a skill that can...", o… |
| [`graphify`](skills/graphify/) | Use for any question about a codebase, its architecture, file relationships, or project content — especially when graphify-out/ exists, where the q… |
| [`llm-council`](skills/llm-council/) | Run any question, idea, or decision through a council of 5 AI advisors who independently analyze it, peer-review each other anonymously, and synthe… |
| [`notebooklm`](skills/notebooklm/) | Complete API for Google NotebookLM - full programmatic access including features not in the web UI. Create notebooks, add sources, generate all art… |
| [`kimi-pdf`](skills/kimi-pdf/) | Professional PDF solution. Create PDFs using HTML+Paged.js (academic papers, reports, documents). Process existing PDFs using Python (read, extract… |
| [`last30days`](skills/last30days/) | Research what people actually say about any topic in the last 30 days. Pulls posts and engagement from Reddit, X, YouTube, TikTok, Hacker News, Pol… |
## Procedência e licença

A maior parte destas skills **não é minha**. Vieram de fontes públicas — Anthropic, marketplaces de plugin, repositórios de autores independentes (`last30days` é de [mvanhorn](https://github.com/mvanhorn/last30days-skill), por exemplo) — e algumas foram ajustadas para o meu fluxo. Nove declaram MIT no próprio frontmatter; `humanizer`, `notebooklm`, `task-observer` e `ui-styling` trazem LICENSE próprio, que continua valendo dentro da pasta.

Este repositório é um espelho de trabalho, publicado para consulta e para reinstalar a configuração numa máquina nova. Se você é autor de alguma dessas skills e quer atribuição diferente ou remoção, abra uma issue.

O que eu escrevi ou reescrevi de fato está sinalizado no `SKILL.md` de cada pasta.

## O que não está aqui

- **`edvid`** — minha skill de edição de vídeo, 1,3 GB com assets de marca e um `.env`. Fica em repositório privado.
- `node_modules`, `.venv`, `__pycache__` — reproduzíveis por um comando.
- Qualquer credencial. A varredura antes de publicar saiu limpa.

## Repositórios relacionados

- [claude-setup](https://github.com/geovanejunior92-debug/claude-setup) — plugins, conectores MCP, hooks e CLIs que completam esse ambiente
- [claude-memory](https://github.com/geovanejunior92-debug/claude-memory) — o sistema de memória persistente entre sessões e entre agentes
