# SPEC â€” ARCKHÉ Agent Runtime (formato-curso-v2)

Curso ARCKHÉ AI (aberto e gratuito) que **ensina a usar o kit** `linnoff88-dev/ARCKHÉ-agent-runtime`.
TÃ­tulo exato: **ARCKHÉ Agent Runtime â€” faÃ§a qualquer IA usar qualquer ferramenta**. courseId = `agrt`.
Skill de formato: `~/.claude/skills/formato-curso-v2/` (erros crÃ­ticos #1â€“#31 valem).

Fonte da verdade do conteÃºdo: o kit em `~/projetos/ARCKHÉ-agent-runtime` (README, AGENTS.md, CLAUDE.md, CHANGELOG, `runtime/`).
**NÃ£o editar nada no kit.** Ler Ã  vontade.

## PÃºblico e tom

- Comunidade ARCKHÉ AI, 30+, jÃ¡ usa chat de IA, ouviu falar em Claude Code/Codex, **nÃ£o precisa ser programador**, mas vai usar o terminal: cada termo tÃ©cnico Ã© definido na 1Âª vez (box "ðŸ†• Novo aqui?").
- Personagens fixos (usar nos exemplos):
  - **Clara, 47, dona de clÃ­nica** com a agenda numa planilha. Profissionais da clÃ­nica: **Dra. Ana** e **Dr. Bruno** (sÃ£o os do `runtime/exemplos/agenda.csv`).
  - **SÃ´nia, 51, contadora**. O cliente dela Ã© uma distribuidora cujo **ERP nÃ£o tem API**, sÃ³ exporta CSV de vendas (`runtime/exemplos/erp-vendas.csv`: clientes Mercado Sol, Padaria Lua, EmpÃ³rio Mar).
- Tom: direto, frases curtas, parÃ¡grafos de 2â€“4 linhas, sem coachzinho, portuguÃªs correto com acentos.
- **NÃ£o citar nomes de criadores, canais ou vÃ­deos de terceiros.** Falar sÃ³ "vÃ­deos que circularam sobre mods do Claude Code".
- Casos de falha do ARCKHÉ: anÃ´nimos ("aconteceu num projeto nosso").

## Tese (atravessa o curso)

Engenharia reversa **nÃ£o Ã© produto, Ã© tÃ©cnica de descoberta**. Use sempre a via mais estÃ¡vel que existir:
**API â†’ MCP â†’ CLI â†’ SDK â†’ uso do computador â†’ ponte local â†’ engenharia reversa (sÃ³ laboratÃ³rio)**.
Hoje quase tudo que os vÃ­deos de mods fizeram por engenharia reversa tem via oficial: `claude --bg` / `claude agents` (sessÃµes paralelas), plugins oficiais do Claude Code (mods), `codex exec` (Claude chamando o Codex).
O kit funciona pela **assinatura** do Claude Code e/ou do Codex; nenhuma API paga Ã© prÃ©-requisito.

## VocabulÃ¡rio fixo (um nome por conceito)

- **via** = nÃ­vel da escada (1 API Â· 2 MCP Â· 3 CLI Â· 4 SDK Â· 5 uso do computador Â· 6 ponte local Â· 7 engenharia reversa)
- **ponte** = o que transforma uma via em algo que o agente chama (script, servidor MCP)
- **receita** = arquivo `runtime/receitas/R*.md` com passos + **Prova**
- **prova** = critÃ©rio `comando â†’ saÃ­da esperada`
- **N0â€“N4** = autonomia (N0 sÃ³ conversa Â· N1 prepara, humano executa Â· N2 executa depois de pedir Â· N3 executa e avisa Â· N4 executa sem aviso)
- **nÃ­vel de modelo** = super / topo / executor / menor
- **cota** = o limite de uso da assinatura (nÃ£o Ã© dÃ³lar)

## COMANDOS PERMITIDOS (nenhum outro entra numa pÃ¡gina)

Tier A = rodado nesta mÃ¡quina em 2026-10-05 (saÃ­da real abaixo, pode ser mostrada como saÃ­da).
Tier B = provado no `CHANGELOG.md` 0.1.0 do kit (pode citar o resultado do CHANGELOG).
Tier C = estÃ¡ numa receita com linha "Prova" (Fase 2). Mostrar o comando exatamente e citar a Prova como **"resultado esperado"**, nunca inventar saÃ­da de terminal.

| Comando (verbatim) | Fonte | Tier | SaÃ­da/prova |
|---|---|---|---|
| `git clone https://github.com/linnoff88-dev/ARCKHÉ-agent-runtime meu-projeto` / `cd meu-projeto` | README | â€” | â€” |
| `node runtime/scripts/doctor.mjs` | README, LEIA-ME | A | ver bloco DOCTOR |
| `npm i -g @anthropic-ai/claude-code` Â· `npm i -g @openai/codex` Â· `codex login` | doctor.mjs (dicas) | â€” | â€” |
| `claude` / `codex` (abrir na pasta) | README | â€” | â€” |
| `chmod +x runtime/pontes/codex-exec.sh` | R1 | â€” | â€” |
| `runtime/pontes/codex-exec.sh "Responda apenas PONG"` | R1 | B | `PONG` |
| `runtime/pontes/codex-exec.sh "Crie notas.txt com a palavra OK" "$PWD" workspace-write` | R1 | B | `cat notas.txt` â†’ `OK` |
| `runtime/pontes/codex-exec.sh "x" . danger-full-access` | CHANGELOG | B | `sandbox recusado pela POLITICA`, saÃ­da 2 |
| `cat notas.txt` | R1 | B | `OK` |
| variÃ¡veis `CODEX_MODELO` (padrÃ£o `gpt-6-luna`) e `CODEX_TIMEOUT` (padrÃ£o `600`) | R1 | â€” | â€” |
| `-c sandbox_workspace_write.network_access=true` (sÃ³ citar como ajuste da ponte, anotado em LIMITES.md) | R1 | â€” | â€” |
| `node runtime/pontes/mcp-modelo/server.mjs --selftest` | R3 | A | ver bloco SELFTEST |
| `claude mcp list` | R3 | A | linha `ponte-modelo: node runtime/pontes/mcp-modelo/server.mjs - âœ” Connected` |
| `codex mcp add ponte-modelo -- node "$PWD/runtime/pontes/mcp-modelo/server.mjs"` | R3 | C | â€” |
| `claude mcp add ponte-modelo -- node runtime/pontes/mcp-modelo/server.mjs` | comentÃ¡rio do server.mjs | C | â€” |
| `claude -p "Use a tool listar_horarios_livres da ponte-modelo e diga os horÃ¡rios livres de 2026-10-07."` | R3 | C | esperado: 08:00 (Dra. Ana) e 16:00 (Dr. Bruno) |
| `PONTE_DADOS=/caminho/da/exportacao` (campo `env` do `.mcp.json`) | R3 | â€” | â€” |
| `npm i -g agent-browser` Â· `agent-browser install` | R5 | C | â€” |
| `agent-browser open https://example.com` Â· `agent-browser get title` Â· `agent-browser close` | R5 | C | esperado: `Example Domain` |
| `claude -p "Use o time (planejador, executor, revisor). Tarefa: crie saudacao.txt com a frase 'OlÃ¡, comunidade ARCKHÉ'. Termine com a resposta do revisor."` | R2 | B | `saudacao.txt` correto, revisor `APROVADO`; custo ~US$ 0,73 equivalente de API (na assinatura Ã© cota, nÃ£o cobranÃ§a) |
| `cat saudacao.txt` | R2 | B | a frase |
| `claude --bg --permission-mode plan --name revisor "Leia runtime/POLITICA.md e responda em uma linha qual Ã© o teto de 'Enviar'."` | R4 | C | â€” |
| `claude --bg --model sonnet --name executor "Crie resumo.md com 3 linhas sobre o que Ã© este kit."` | R4 | C | â€” |
| `node runtime/scripts/observar.mjs` Â· `node runtime/scripts/observar.mjs --todas` | R4 | A | ver bloco OBSERVAR |
| `claude logs <id>` Â· `claude attach <id>` Â· `claude stop <id>` | R4 | C | â€” |
| `node runtime/scripts/verificar.mjs runtime/exemplos/goal-exemplo.md` | R6 | A | ver bloco VERIFICAR |
| `claude --help` Â· `codex --help` | ROTEAMENTO | â€” | â€” |
| `claude --plugin-dir /caminho/do/kit/runtime/mods/runtime-guarda` (levar a guarda a outro projeto, sÃ³ nesta sessÃ£o) | R7 | B (0.3.0) | `rm -r pasta` barrado pelo "Raio", pasta intacta; Edit em arquivo de outra sessÃ£o barrado pela "colisÃ£o" |
| prova do raio (R7, verbatim): `mkdir -p /tmp/teste-raio/x && echo a > /tmp/teste-raio/x/a && cd /tmp/teste-raio` e `printf '{"cwd":"%s","tool_name":"Bash","tool_input":{"command":"rm -r x"}}' "$PWD" \| node /caminho/do/kit/runtime/mods/runtime-guarda/hooks/raio.mjs` | R7 | B (0.3.0) | esperado: `"permissionDecision":"ask"` e `Raio: este comando apaga 1 arquivo(s)` |
| `ARCKHÉ_COLISAO_MIN=60` (muda a janela de 30 min) | R7 | â€” | â€” |
| `claude --plugin-dir runtime/mods/runtime-painel` e, na sessÃ£o, `/painel` | R7 | B (0.3.0) | painel com sessÃµes do `claude --bg`, botÃµes Atualizar e Parar |
| `claude plugin validate runtime/mods/runtime-painel` Â· `claude plugin test runtime/mods/runtime-painel` | R7 | B (0.3.0) | passa Â· `1 pass` |

**Kit 0.3.0 (commit e36b7ed):** 7 receitas R1â€“R7. O CHANGELOG agora tem as provas da 0.2.0 (R3â€“R6: selftest, `claude mcp list` Connected, `claude -p` com 08:00 Dra. Ana e 16:00 Dr. Bruno, `claude --bg` + observar com sessÃ£o `background â€¦ done` que respondeu "N2", verificar 4/4 e FALHA saÃ­da 1, agent-browser `Example Domain`) e da 0.3.0 (guarda e painel). Portanto os Tier C acima viraram Tier B: pode citar "provado no CHANGELOG 0.2.0/0.3.0".
**Aprendido (CHANGELOG 0.2.0):** `claude --bg` exige pasta marcada como confiÃ¡vel â€” o aviso abre com **"No, exit" selecionado** (mude para "Yes, I trust this folder") â€” e **nÃ£o aceita `-p`** (`--bg and --print conflict`).
**Guarda jÃ¡ vem ligada no kit** pelo `.claude/settings.json` (hooks PreToolUse/PostToolUse chamando `runtime/mods/runtime-guarda/hooks/colisao.mjs` e `raio.mjs`). Guarda nunca decide sozinha: pergunta (N2). ColisÃ£o: arquivo que outra sessÃ£o editou, ou que mudou por fora, nos Ãºltimos 30 min â†’ pergunta seguir / worktree / cancelar. Raio: antes de `rm` ou `git clean` que apagaria arquivos existentes â†’ mostra quantos, tamanho e primeiros caminhos. Registro em `~/.local/state/ARCKHÉ-runtime/toques.json`, limpa apÃ³s 24 h. Limite: o Codex ainda nÃ£o tem gancho "antes de editar"; a colisÃ£o **detecta** ediÃ§Ãµes do Codex pela data do arquivo. Mods rodam com as permissÃµes do Claude Code: ler o cÃ³digo de mod de terceiro antes de instalar.

Prompts para colar no agente (podem ser criados, desde que sÃ³ mandem o agente usar arquivos/comandos acima).
Prompt do README (verbatim): `Leia runtime/LEIA-ME.md e me ajude a preencher o CAPACIDADES.md para o meu trabalho.`
Prompt de R1 (verbatim): `Use runtime/pontes/codex-exec.sh para pedir ao Codex uma revisÃ£o do arquivo README.md: o que estÃ¡ confuso para um iniciante? Depois compare com a sua opiniÃ£o.`
Prompt de R2 (verbatim): `Use o time: o planejador planeja, o executor faz e o revisor confere. Tarefa: crie saudacao.txt com a frase "OlÃ¡, comunidade ARCKHÉ".`
Prompt de R5 (verbatim): `Use o agent-browser para abrir <site>, ler a tabela de preÃ§os e me devolver em CSV. NÃ£o clique em botÃµes de envio ou compra: se precisar, pare e me pergunte.`
Prompt de R6 (verbatim): `/goal Cumpra o goal em meu-goal.md. Depois de cada etapa rode node runtime/scripts/verificar.mjs meu-goal.md. SÃ³ pare com todos OK ou num portÃ£o humano do goal.`

### SaÃ­das reais (Tier A)

DOCTOR (`node runtime/scripts/doctor.mjs`, saÃ­da 0):
```
node    ok        24.13.0
claude  ok        2.1.289   login: abra `claude` uma vez; R2 usa ele
codex   ok        0.159.2   Logged in using ChatGPT
ollama  ok        0.33.2    opcional: modelos locais grÃ¡tis

PRONTO: siga para runtime/receitas/R1-claude-usa-codex.md
```
SELFTEST:
```
tools: 2 (listar_horarios_livres, resumo_vendas)
2026-10-06 09:00 Â· Dra. Ana
2026-10-06 10:00 Â· Dra. Ana
2026-10-06 15:00 Â· Dr. Bruno
TOTAL: R$ 856.00
```
OBSERVAR:
```
id        tipo        nome        estado  iniciada hÃ¡
d6816239  background  r4-revisor  done    7 min

ver saÃ­da: claude logs <id> Â· entrar: claude attach <id> Â· parar: claude stop <id>
```
VERIFICAR (saÃ­da 0):
```
OK     node runtime/pontes/mcp-modelo/server.mjs --selftest
OK     node runtime/pontes/mcp-modelo/server.mjs --selftest
OK     node runtime/pontes/mcp-modelo/server.mjs --selftest
OK     node runtime/scripts/doctor.mjs

4/4 critÃ©rios OK
```
Conta de conferÃªncia do `TOTAL: R$ 856.00`: 10Ã—18,50 + 25Ã—5,20 + 40Ã—5,20 + 6Ã—18,50 + 12Ã—18,50 = 185 + 130 + 208 + 111 + 222 = 856.

### Arquivos do kit que podem ser mostrados (conteÃºdo real â€” copiar do kit, nÃ£o reescrever)

`runtime/LEIA-ME.md` (ciclo e escada), `runtime/CAPACIDADES.md` (tabela + exemplos), `runtime/POLITICA.md` (N0â€“N4, teto por aÃ§Ã£o, Aprendizado), `runtime/ROTEAMENTO.md` (4 nÃ­veis + 4 regras), `runtime/FALHAS.md` (linha real: doctor lia sÃ³ stdout), `runtime/LIMITES.md`, `AGENTS.md`, `CLAUDE.md`, `.claude/settings.json` (deny `rm -rf`, `git push --force`, `git push -f`, `git reset --hard`; `enabledMcpjsonServers: ["ponte-modelo"]`), `.mcp.json`, `.claude/agents/{planejador,executor,revisor}.md`, `runtime/exemplos/*`, `runtime/exemplos/goal-exemplo.md`, receitas R1â€“R6.
Mods: `runtime/mods/runtime-guarda` (colisÃ£o + raio, ligada no kit) e `runtime/mods/runtime-painel` (opcional, `/painel`) â€” receita `R7-guarda-e-painel.md`, provas no CHANGELOG 0.3.0.
O execuÃ§Ã£o-longa Ã© citado como link `https://github.com/linnoff88-dev/execucao-longa` (Ã© o que o kit linka).

## Mapa do curso (CONGELADO â€” tÃ­tulos h2 dos tÃ³picos = tÃ­tulos no Ã­ndice da trilha)

Cada mÃ³dulo: 6 tÃ³picos, `~35 min`, nÃ­vel entre parÃªnteses. Emoji do card entre colchetes.

### T1 Â· ðŸ§­ Descobrir (emerald) â€” nav "Descobrir"
- **1.1 [ðŸ§­] Engenharia reversa nÃ£o Ã© produto** â€” "TÃ©cnica, nÃ£o produto" Â· Fundamento
  1. Veja o que os vÃ­deos de mods mostraram
  2. Separe descoberta de produto
  3. ConheÃ§a as vias oficiais de hoje
  4. Entenda o que Ã© o kit
  5. Percorra o ciclo de sete etapas
  6. ConheÃ§a a Clara, a SÃ´nia e o mapa do curso
- **1.2 [ðŸ©º] Instalar e diagnosticar** â€” "doctor diz PRONTO" Â· PrÃ¡tico
  1. Confira o que vocÃª precisa ter
  2. Clone o kit na sua mÃ¡quina
  3. Rode o diagnÃ³stico
  4. Leia cada linha do doctor
  5. Veja como os dois agentes leem as mesmas regras
  6. FaÃ§a o primeiro pedido ao agente
- **1.3 [ðŸªœ] A escada das vias** â€” "A mais alta que existir" Â· Fundamento
  1. Suba os sete degraus da escada
  2. Entenda por que estabilidade manda
  3. Exija teste antes do "nÃ£o dÃ¡"
  4. Suba a escada com o ERP da SÃ´nia
  5. Suba a escada com a agenda da Clara
  6. Suba a escada com o seu sistema
- **1.4 [ðŸ—ºï¸] O mapa de capacidades** â€” "Sem linha, sem uso" Â· PrÃ¡tico
  1. Leia as colunas do CAPACIDADES.md
  2. Entenda as duas linhas que jÃ¡ vÃªm prontas
  3. Use os exemplos para copiar
  4. Preencha o mapa com o agente
  5. SÃ³ deixe entrar linha testada
  6. Olhe o software antes de dizer impossÃ­vel

### T2 Â· ðŸ”Œ Conectar (blue) â€” nav "Conectar"
- **2.1 [ðŸ¤] Claude usa o Codex** â€” "Uma ponte por CLI" Â· PrÃ¡tico (receita R1)
  1. Entenda a ponte codex-exec
  2. Teste a ponte sozinha
  3. PeÃ§a uma segunda opiniÃ£o de dentro do Claude
  4. Deixe o Codex alterar arquivos
  5. Veja a polÃ­tica recusar o perigoso
  6. Ajuste modelo, tempo e erros comuns
- **2.2 [ðŸ”Œ] Sua primeira ponte MCP** â€” "Arquivo vira ferramenta" Â· PrÃ¡tico (receita R3)
  1. Entenda o que Ã© MCP
  2. ConheÃ§a as duas ferramentas da ponte-modelo
  3. Teste a ponte sozinha
  4. Conecte a ponte ao Claude Code
  5. Use a ferramenta pelo agente
  6. Conecte a mesma ponte ao Codex
- **2.3 [ðŸ—ï¸] A ponte do seu sistema** â€” "Troque o CSV, mantenha a regra" Â· PrÃ¡tico (R3 passo 4)
  1. Ache a exportaÃ§Ã£o do seu sistema
  2. Aponte a ponte para os seus arquivos
  3. Troque as colunas com a ajuda do agente
  4. Mantenha a ponte sÃ³ de leitura
  5. Confira o resumo da SÃ´nia na mÃ£o
  6. Registre a ponte no CAPACIDADES.md
- **2.4 [ðŸŒ] Navegador com polÃ­tica** â€” "Ler pode, pagar nunca" Â· PrÃ¡tico (receita R5)
  1. Use o navegador sÃ³ como penÃºltimo recurso
  2. Instale o navegador para agentes
  3. Teste sÃ³ a leitura
  4. PeÃ§a ao agente com limite escrito
  5. Cole as regras do navegador no AGENTS.md
  6. Lembre que login Ã© com vocÃª

### T3 Â· âš™ï¸ Rotear e executar (purple) â€” nav "Rotear e executar"
- **3.1 [ðŸŽšï¸] Modelo certo, cota rende** â€” "Comece pelo menor" Â· Fundamento (ROTEAMENTO.md)
  1. Entenda por que cota nÃ£o Ã© dÃ³lar
  2. Leia os quatro nÃ­veis de modelo
  3. Comece pelo menor que resolve
  4. PeÃ§a revisÃ£o a outro modelo
  5. Monte time sÃ³ quando compensa
  6. Mantenha a tabela atualizada
- **3.2 [ðŸ‘¥] Time de trÃªs papÃ©is** â€” "Planeja, faz, confere" Â· PrÃ¡tico (receita R2)
  1. ConheÃ§a o planejador, o executor e o revisor
  2. Leia os arquivos dos papÃ©is
  3. Rode o time pela tela do Claude
  4. Rode o time sem abrir a tela
  5. Use o time no seu trabalho
  6. Troque modelos e crie papÃ©is
- **3.3 [ðŸ§µ] Time em segundo plano** â€” "O Threads oficial" Â· PrÃ¡tico (receita R4)
  1. Entenda a versÃ£o oficial das sessÃµes paralelas
  2. Marque a pasta como confiÃ¡vel
  3. Solte as sessÃµes em segundo plano
  4. Acompanhe com o observar
  5. Entre, leia e pare uma sessÃ£o
  6. Junte os resultados sem estourar a cota
- **3.4 [ðŸŽ¯] Agente longo com verificaÃ§Ã£o** â€” "Pronto Ã© prova, nÃ£o palpite" Â· PrÃ¡tico (receita R6)
  1. Entenda por que o agente acha que terminou
  2. Escreva critÃ©rios comando â†’ saÃ­da
  3. Rode o verificar no goal de exemplo
  4. Quebre um critÃ©rio de propÃ³sito
  5. Rode o agente atÃ© passar
  6. Coloque portÃµes humanos e anote falhas

### T4 Â· ðŸ›¡ï¸ Governar e aprender (amber) â€” nav "Governar e aprender"
- **4.1 [ðŸš¦] PolÃ­tica de autonomia** â€” "Prepara e pede" Â· Fundamento (POLITICA.md)
  1. Leia os cinco nÃ­veis de autonomia
  2. Use o teto por tipo de aÃ§Ã£o
  3. Entenda por que "sempre permitir" tem teto
  4. Veja o bloqueio no Claude Code
  5. Aplique a polÃ­tica no Codex
  6. Siga as trÃªs regras de integraÃ§Ã£o
- **4.2 [ðŸ“š] O agente propÃµe, vocÃª aprova** â€” "Regra nova sÃ³ com seu sim" Â· PrÃ¡tico
  1. Entenda por que o agente nÃ£o muda as prÃ³prias regras
  2. Preencha a tabela Aprendizado
  3. Promova o aprovado para as Lessons
  4. Anote cada falha em uma linha
  5. Anote o que o ambiente barrou
  6. FaÃ§a a revisÃ£o da semana com o agente
- **4.3 [ðŸ§±] Guarda e painel** â€” "Pergunta antes do estrago" Â· PrÃ¡tico (receita R7)
  1. Entenda o que Ã© um mod do Claude Code
  2. Veja a guarda de colisÃ£o em aÃ§Ã£o
  3. Prove o raio antes de apagar
  4. Leve a guarda para outro projeto
  5. Abra o painel do time
  6. Leia o cÃ³digo antes de instalar um mod
- **4.4 [ðŸ§ª] LaboratÃ³rio e projeto final** â€” "Sua ponte e seu time" Â· Projeto
  1. Volte Ã  escada antes do laboratÃ³rio
  2. Trate engenharia reversa como laboratÃ³rio
  3. Respeite termos de uso e credenciais
  4. Escolha seu sistema e preencha o mapa
  5. Construa a ponte e rode o time
  6. Entregue com o verificar e uma liÃ§Ã£o aprovada

## Arquivos e montagem (NÃƒO escrever `<head>`, nav nem rodapÃ© Ã  mÃ£o)

Cada pÃ¡gina Ã© montada por `python3 scripts/montar.py` a partir de partes:
- `context/partes/` â€” cabeÃ§a, nav e cauda compartilhadas (NINGUÃ‰M edita alÃ©m do autor do curso).
- Corpo de mÃ³dulo: `context/corpos/modulo-X-Y.html`. ComeÃ§a em `<nav aria-label="Trilha de navegaÃ§Ã£o"` e termina no fechamento `</div>` do grid (depois de `</aside>`). Depois do corpo, opcionalmente, uma linha `<!--CHECKS-->` seguida de JS puro com as chamadas `ARCKHÉ.registerCheck(...)` (sem `<script>`).
- Corpo de Ã­ndice de trilha: `context/corpos/trilhaN.html`. ComeÃ§a em `<header` e termina depois do Ãºltimo modal.
- Primeira linha de todo corpo: `<!--TITLE: <tÃ­tulo da aba sem o sufixo> -->`.
- MÃ³dulo-modelo (CONGELADO, sÃ³ ler): `context/corpos/modulo-1-1.html`. Ãndice-modelo (CONGELADO): `context/corpos/trilha1.html`. Copiar padrÃµes cortando por marcador de texto, nunca por nÃºmero de linha.

## Regras de cada mÃ³dulo

- 500â€“850 linhas no HTML montado (â‰ˆ 330â€“700 linhas de corpo). 6 `<section id="topico-N" data-ARCKHÉ-topic="modulo-X-Y#topico-N">`, EXATAMENTE 6.
- Cada seÃ§Ã£o: cÃ­rculo numerado grande, h2 = tÃ­tulo do mapa acima (idÃªntico), botÃ£o "Tenho dÃºvida" (`data-ARCKHÉ-doubt-toggle`), parÃ¡grafos com `data-ARCKHÉ-block="mX-Y-tN-pK"`, botÃ£o "Marcar como lido" no fim com `flex justify-start`.
- VARIEDADE por mÃ³dulo: â‰¥2 grids âœ“/âœ— ou comparaÃ§Ã£o, â‰¥1 timeline (passos numerados), â‰¥2 tip boxes (`bg-primary/10 border-primary/30`), tabela quando couber, â‰¥1 box "ðŸ†• Novo aqui?" definindo termo na 1Âª apariÃ§Ã£o, grid de 4 mini-cards "conceitos-chave" na maioria das seÃ§Ãµes, 1 box de alerta vermelho quando fizer sentido.
- **SVG:** â‰¥2 SVGs inline por mÃ³dulo (visual-first). Estilo do modelo: grid de pontos, glow `stdDeviation="1.8"` sÃ³ na caixa-foco, `font-family="Inter,sans-serif"`, `role="img"` + `aria-label` descritivo, `class="w-full h-auto"`, **ids prefixados pelo mÃ³dulo** (ex.: `m23-grid`, `m23b-arrow`). AnimaÃ§Ã£o sÃ³ com as classes `wf-a`/`wf-flow`. Logo abaixo de cada SVG: `<p class="text-sm text-neutral-400 mb-6"><strong class="text-neutral-300">Como ler o desenho:</strong> â€¦</p>`.
- **Terminal:** comando copiÃ¡vel num code box "copy-run" (ver modelo, tÃ³pico 3): cabeÃ§alho "ðŸŽ¯ Objetivo: â€¦", instruÃ§Ã£o de onde rodar, `<pre class="font-mono â€¦">` com o comando REAL (sÃ³ da tabela de comandos permitidos), rodapÃ© "Como verificar:". SaÃ­da real (Tier A) pode aparecer num segundo `<pre>` com rÃ³tulo "SaÃ­da real (05/10/2026)". Tier C: rÃ³tulo "Resultado esperado (pela receita)" e o texto da Prova, sem fingir terminal.
- Snippet do code box de terminal (trocar a cor da trilha; T1 = emerald):
```html
      <div class="bg-dark-800 rounded-xl border border-emerald-500/30 overflow-hidden mb-6">
        <div class="px-5 py-3 bg-emerald-900/20 border-b border-emerald-500/30"><span class="text-emerald-400 font-semibold text-sm">ðŸŽ¯ Objetivo: saber o que estÃ¡ instalado e logado</span></div>
        <div class="p-5">
          <p class="text-sm text-neutral-400 mb-3">No terminal, dentro da pasta do kit:</p>
          <pre class="font-mono text-sm text-neutral-200 whitespace-pre-wrap bg-dark-900/60 rounded-lg p-4 border border-dark-600">node runtime/scripts/doctor.mjs</pre>
          <p class="text-xs text-neutral-500 mt-4 mb-2">SaÃ­da real (05/10/2026, Linux):</p>
          <pre class="font-mono text-xs text-neutral-400 whitespace-pre-wrap bg-dark-900/60 rounded-lg p-4 border border-dark-600">node    ok        24.13.0
...
PRONTO: siga para runtime/receitas/R1-claude-usa-codex.md</pre>
        </div>
        <div class="px-5 py-3 bg-dark-700/40 border-t border-dark-600 text-neutral-300 text-sm"><strong class="text-emerald-400">Como verificar:</strong> a Ãºltima linha comeÃ§a com <code>PRONTO</code>. Se aparecer <code>FALTA</code>, veja o tÃ³pico 4.</div>
      </div>
```
  Para prompt de agente, o mesmo box com "Abra <code>claude</code> na pasta do kit e cole:" e o prompt no `<pre>`.
  Para Tier B/C, troque "SaÃ­da real" por "Resultado provado no CHANGELOG 0.x.0:" e escreva sÃ³ o que o CHANGELOG/receita diz.
- Escapar `<` e `>` dentro de `<pre>` como `&lt;` `&gt;`. VariÃ¡veis como `&lt;assim&gt;`.
- 1 checagem leve por mÃ³dulo (`data-ARCKHÉ-check="modulo-X-Y#q1"`, 3 opÃ§Ãµes) + `ARCKHÉ.registerCheck` depois de `<!--CHECKS-->`, com explicaÃ§Ã£o por opÃ§Ã£o.
- TOC lateral (`data-ARCKHÉ-toc`) com os 6 tÃ³picos, tÃ­tulos curtos.
- Meter do mÃ³dulo no header (`data-ARCKHÉ-meter="modulo:X-Y"`, "0 de 6").
- Resumo final (5 âœ“), "PrÃ³ximo mÃ³dulo", botÃµes â† trilha / prÃ³ximo â†’. Ãšltimo mÃ³dulo da trilha aponta para `../trilhaN+1/index.html`; o 4.4 aponta para `../../index.html` ("Voltar ao inÃ­cio").
- Breadcrumb: InÃ­cio / Trilha N / MÃ³dulo X.Y.

## Regras do Ã­ndice de trilha

Copiar `context/corpos/trilha1.html`: header com gradiente + hero SVG novo (tema da trilha, ids `tNh-â€¦`) + stats (4 MÃ³dulos, 24 TÃ³picos, ~2h20, NÃ­vel) + meter `trilha:N` ("0 de 24"); "Mapa da trilha" (4 cards-Ã¢ncora, subtÃ­tulo PUNCHY = o texto entre aspas do mapa, emoji no tÃ­tulo, `~35 min`); h2 "ConteÃºdo detalhado"; um card por mÃ³dulo com `id="modulo-X-Y" data-ARCKHÉ-module data-ARCKHÉ-track`, meter do mÃ³dulo, 6 tÃ³picos expansÃ­veis (cÃ­rculo numerado, emoji, tÃ­tulo = MESMO tÃ­tulo do h2, subtÃ­tulo curto, 3 partes "O que Ã© / Por que aprender / Conceitos-chave", `aria-expanded`/`aria-controls` â†’ `id="tN-X-Y"` com N = nÃºmero do tÃ³pico, ex. `t3-2-4`), botÃµes "Ver em Modal" e "Ver Completo" Ã  esquerda (`justify-start`); navegaÃ§Ã£o â† trilha anterior / prÃ³xima trilha â†’; modais com iframe (um por mÃ³dulo).

## Cores

| Trilha | Tailwind | SVG primÃ¡ria | claro | fill caixa-foco |
|---|---|---|---|---|
| T1 | emerald | `#34d399` | `#a7f3d0` | `#0e2018` |
| T2 | blue | `#60a5fa` | `#bfdbfe` | `#0f1b33` |
| T3 | purple | `#c084fc` | `#e9d5ff` | `#1e1233` |
| T4 | amber | `#fbbf24` | `#fde68a` | `#2a1d06` |

Ciano `#38bdf8` (claro `#bae6fd`, fill `#0b1f2e`) Ã© sempre a secundÃ¡ria. Vermelho de alerta: stroke `#f87171`, fill `#2a0f0f`, texto `#fca5a5`.
BotÃ£o sÃ³lido: `bg-<cor>-600 hover:bg-<cor>-500 text-white`.
