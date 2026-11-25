# SPEC ê¢â¬â ARCKHê Agent Runtime (formato-curso-v2)

Curso ARCKHê AI (aberto e gratuito) que **ensina a usar o kit** `linnoff88-dev/ARCKHê-agent-runtime`.
TêÂ­tulo exato: **ARCKHê Agent Runtime ê¢â¬â faêÂ§a qualquer IA usar qualquer ferramenta**. courseId = `agrt`.
Skill de formato: `~/.claude/skills/formato-curso-v2/` (erros crêÂ­ticos #1ê¢â¬â#31 valem).

Fonte da verdade do conteêÂºdo: o kit em `~/projetos/ARCKHê-agent-runtime` (README, AGENTS.md, CLAUDE.md, CHANGELOG, `runtime/`).
**NêÂ£o editar nada no kit.** Ler êÂ  vontade.

## PêÂºblico e tom

- Comunidade ARCKHê AI, 30+, jêÂ¡ usa chat de IA, ouviu falar em Claude Code/Codex, **nêÂ£o precisa ser programador**, mas vai usar o terminal: cada termo têÂ©cnico êÂ© definido na 1êÂª vez (box "ê°Å¸â â¢ Novo aqui?").
- Personagens fixos (usar nos exemplos):
  - **Clara, 47, dona de clêÂ­nica** com a agenda numa planilha. Profissionais da clêÂ­nica: **Dra. Ana** e **Dr. Bruno** (sêÂ£o os do `runtime/exemplos/agenda.csv`).
  - **SêÂ´nia, 51, contadora**. O cliente dela êÂ© uma distribuidora cujo **ERP nêÂ£o tem API**, sêÂ³ exporta CSV de vendas (`runtime/exemplos/erp-vendas.csv`: clientes Mercado Sol, Padaria Lua, EmpêÂ³rio Mar).
- Tom: direto, frases curtas, parêÂ¡grafos de 2ê¢â¬â4 linhas, sem coachzinho, portuguêÂªs correto com acentos.
- **NêÂ£o citar nomes de criadores, canais ou vêÂ­deos de terceiros.** Falar sêÂ³ "vêÂ­deos que circularam sobre mods do Claude Code".
- Casos de falha do ARCKHê: anêÂ´nimos ("aconteceu num projeto nosso").

## Tese (atravessa o curso)

Engenharia reversa **nêÂ£o êÂ© produto, êÂ© têÂ©cnica de descoberta**. Use sempre a via mais estêÂ¡vel que existir:
**API ê¢â â MCP ê¢â â CLI ê¢â â SDK ê¢â â uso do computador ê¢â â ponte local ê¢â â engenharia reversa (sêÂ³ laboratêÂ³rio)**.
Hoje quase tudo que os vêÂ­deos de mods fizeram por engenharia reversa tem via oficial: `claude --bg` / `claude agents` (sessêÂµes paralelas), plugins oficiais do Claude Code (mods), `codex exec` (Claude chamando o Codex).
O kit funciona pela **assinatura** do Claude Code e/ou do Codex; nenhuma API paga êÂ© prêÂ©-requisito.

## VocabulêÂ¡rio fixo (um nome por conceito)

- **via** = nêÂ­vel da escada (1 API êÂ· 2 MCP êÂ· 3 CLI êÂ· 4 SDK êÂ· 5 uso do computador êÂ· 6 ponte local êÂ· 7 engenharia reversa)
- **ponte** = o que transforma uma via em algo que o agente chama (script, servidor MCP)
- **receita** = arquivo `runtime/receitas/R*.md` com passos + **Prova**
- **prova** = critêÂ©rio `comando ê¢â â saêÂ­da esperada`
- **N0ê¢â¬âN4** = autonomia (N0 sêÂ³ conversa êÂ· N1 prepara, humano executa êÂ· N2 executa depois de pedir êÂ· N3 executa e avisa êÂ· N4 executa sem aviso)
- **nêÂ­vel de modelo** = super / topo / executor / menor
- **cota** = o limite de uso da assinatura (nêÂ£o êÂ© dêÂ³lar)

## COMANDOS PERMITIDOS (nenhum outro entra numa pêÂ¡gina)

Tier A = rodado nesta mêÂ¡quina em 2026-10-05 (saêÂ­da real abaixo, pode ser mostrada como saêÂ­da).
Tier B = provado no `CHANGELOG.md` 0.1.0 do kit (pode citar o resultado do CHANGELOG).
Tier C = estêÂ¡ numa receita com linha "Prova" (Fase 2). Mostrar o comando exatamente e citar a Prova como **"resultado esperado"**, nunca inventar saêÂ­da de terminal.

| Comando (verbatim) | Fonte | Tier | SaêÂ­da/prova |
|---|---|---|---|
| `git clone https://github.com/linnoff88-dev/ARCKHê-agent-runtime meu-projeto` / `cd meu-projeto` | README | ê¢â¬â | ê¢â¬â |
| `node runtime/scripts/doctor.mjs` | README, LEIA-ME | A | ver bloco DOCTOR |
| `npm i -g @anthropic-ai/claude-code` êÂ· `npm i -g @openai/codex` êÂ· `codex login` | doctor.mjs (dicas) | ê¢â¬â | ê¢â¬â |
| `claude` / `codex` (abrir na pasta) | README | ê¢â¬â | ê¢â¬â |
| `chmod +x runtime/pontes/codex-exec.sh` | R1 | ê¢â¬â | ê¢â¬â |
| `runtime/pontes/codex-exec.sh "Responda apenas PONG"` | R1 | B | `PONG` |
| `runtime/pontes/codex-exec.sh "Crie notas.txt com a palavra OK" "$PWD" workspace-write` | R1 | B | `cat notas.txt` ê¢â â `OK` |
| `runtime/pontes/codex-exec.sh "x" . danger-full-access` | CHANGELOG | B | `sandbox recusado pela POLITICA`, saêÂ­da 2 |
| `cat notas.txt` | R1 | B | `OK` |
| variêÂ¡veis `CODEX_MODELO` (padrêÂ£o `gpt-6-luna`) e `CODEX_TIMEOUT` (padrêÂ£o `600`) | R1 | ê¢â¬â | ê¢â¬â |
| `-c sandbox_workspace_write.network_access=true` (sêÂ³ citar como ajuste da ponte, anotado em LIMITES.md) | R1 | ê¢â¬â | ê¢â¬â |
| `node runtime/pontes/mcp-modelo/server.mjs --selftest` | R3 | A | ver bloco SELFTEST |
| `claude mcp list` | R3 | A | linha `ponte-modelo: node runtime/pontes/mcp-modelo/server.mjs - ê¢Åâ Connected` |
| `codex mcp add ponte-modelo -- node "$PWD/runtime/pontes/mcp-modelo/server.mjs"` | R3 | C | ê¢â¬â |
| `claude mcp add ponte-modelo -- node runtime/pontes/mcp-modelo/server.mjs` | comentêÂ¡rio do server.mjs | C | ê¢â¬â |
| `claude -p "Use a tool listar_horarios_livres da ponte-modelo e diga os horêÂ¡rios livres de 2026-10-07."` | R3 | C | esperado: 08:00 (Dra. Ana) e 16:00 (Dr. Bruno) |
| `PONTE_DADOS=/caminho/da/exportacao` (campo `env` do `.mcp.json`) | R3 | ê¢â¬â | ê¢â¬â |
| `npm i -g agent-browser` êÂ· `agent-browser install` | R5 | C | ê¢â¬â |
| `agent-browser open https://example.com` êÂ· `agent-browser get title` êÂ· `agent-browser close` | R5 | C | esperado: `Example Domain` |
| `claude -p "Use o time (planejador, executor, revisor). Tarefa: crie saudacao.txt com a frase 'OlêÂ¡, comunidade ARCKHê'. Termine com a resposta do revisor."` | R2 | B | `saudacao.txt` correto, revisor `APROVADO`; custo ~US$ 0,73 equivalente de API (na assinatura êÂ© cota, nêÂ£o cobranêÂ§a) |
| `cat saudacao.txt` | R2 | B | a frase |
| `claude --bg --permission-mode plan --name revisor "Leia runtime/POLITICA.md e responda em uma linha qual êÂ© o teto de 'Enviar'."` | R4 | C | ê¢â¬â |
| `claude --bg --model sonnet --name executor "Crie resumo.md com 3 linhas sobre o que êÂ© este kit."` | R4 | C | ê¢â¬â |
| `node runtime/scripts/observar.mjs` êÂ· `node runtime/scripts/observar.mjs --todas` | R4 | A | ver bloco OBSERVAR |
| `claude logs <id>` êÂ· `claude attach <id>` êÂ· `claude stop <id>` | R4 | C | ê¢â¬â |
| `node runtime/scripts/verificar.mjs runtime/exemplos/goal-exemplo.md` | R6 | A | ver bloco VERIFICAR |
| `claude --help` êÂ· `codex --help` | ROTEAMENTO | ê¢â¬â | ê¢â¬â |
| `claude --plugin-dir /caminho/do/kit/runtime/mods/runtime-guarda` (levar a guarda a outro projeto, sêÂ³ nesta sessêÂ£o) | R7 | B (0.3.0) | `rm -r pasta` barrado pelo "Raio", pasta intacta; Edit em arquivo de outra sessêÂ£o barrado pela "colisêÂ£o" |
| prova do raio (R7, verbatim): `mkdir -p /tmp/teste-raio/x && echo a > /tmp/teste-raio/x/a && cd /tmp/teste-raio` e `printf '{"cwd":"%s","tool_name":"Bash","tool_input":{"command":"rm -r x"}}' "$PWD" \| node /caminho/do/kit/runtime/mods/runtime-guarda/hooks/raio.mjs` | R7 | B (0.3.0) | esperado: `"permissionDecision":"ask"` e `Raio: este comando apaga 1 arquivo(s)` |
| `ARCKHê_COLISAO_MIN=60` (muda a janela de 30 min) | R7 | ê¢â¬â | ê¢â¬â |
| `claude --plugin-dir runtime/mods/runtime-painel` e, na sessêÂ£o, `/painel` | R7 | B (0.3.0) | painel com sessêÂµes do `claude --bg`, botêÂµes Atualizar e Parar |
| `claude plugin validate runtime/mods/runtime-painel` êÂ· `claude plugin test runtime/mods/runtime-painel` | R7 | B (0.3.0) | passa êÂ· `1 pass` |

**Kit 0.3.0 (commit e36b7ed):** 7 receitas R1ê¢â¬âR7. O CHANGELOG agora tem as provas da 0.2.0 (R3ê¢â¬âR6: selftest, `claude mcp list` Connected, `claude -p` com 08:00 Dra. Ana e 16:00 Dr. Bruno, `claude --bg` + observar com sessêÂ£o `background ê¢â¬Â¦ done` que respondeu "N2", verificar 4/4 e FALHA saêÂ­da 1, agent-browser `Example Domain`) e da 0.3.0 (guarda e painel). Portanto os Tier C acima viraram Tier B: pode citar "provado no CHANGELOG 0.2.0/0.3.0".
**Aprendido (CHANGELOG 0.2.0):** `claude --bg` exige pasta marcada como confiêÂ¡vel ê¢â¬â o aviso abre com **"No, exit" selecionado** (mude para "Yes, I trust this folder") ê¢â¬â e **nêÂ£o aceita `-p`** (`--bg and --print conflict`).
**Guarda jêÂ¡ vem ligada no kit** pelo `.claude/settings.json` (hooks PreToolUse/PostToolUse chamando `runtime/mods/runtime-guarda/hooks/colisao.mjs` e `raio.mjs`). Guarda nunca decide sozinha: pergunta (N2). ColisêÂ£o: arquivo que outra sessêÂ£o editou, ou que mudou por fora, nos êÂºltimos 30 min ê¢â â pergunta seguir / worktree / cancelar. Raio: antes de `rm` ou `git clean` que apagaria arquivos existentes ê¢â â mostra quantos, tamanho e primeiros caminhos. Registro em `~/.local/state/ARCKHê-runtime/toques.json`, limpa apêÂ³s 24 h. Limite: o Codex ainda nêÂ£o tem gancho "antes de editar"; a colisêÂ£o **detecta** ediêÂ§êÂµes do Codex pela data do arquivo. Mods rodam com as permissêÂµes do Claude Code: ler o cêÂ³digo de mod de terceiro antes de instalar.

Prompts para colar no agente (podem ser criados, desde que sêÂ³ mandem o agente usar arquivos/comandos acima).
Prompt do README (verbatim): `Leia runtime/LEIA-ME.md e me ajude a preencher o CAPACIDADES.md para o meu trabalho.`
Prompt de R1 (verbatim): `Use runtime/pontes/codex-exec.sh para pedir ao Codex uma revisêÂ£o do arquivo README.md: o que estêÂ¡ confuso para um iniciante? Depois compare com a sua opiniêÂ£o.`
Prompt de R2 (verbatim): `Use o time: o planejador planeja, o executor faz e o revisor confere. Tarefa: crie saudacao.txt com a frase "OlêÂ¡, comunidade ARCKHê".`
Prompt de R5 (verbatim): `Use o agent-browser para abrir <site>, ler a tabela de preêÂ§os e me devolver em CSV. NêÂ£o clique em botêÂµes de envio ou compra: se precisar, pare e me pergunte.`
Prompt de R6 (verbatim): `/goal Cumpra o goal em meu-goal.md. Depois de cada etapa rode node runtime/scripts/verificar.mjs meu-goal.md. SêÂ³ pare com todos OK ou num portêÂ£o humano do goal.`

### SaêÂ­das reais (Tier A)

DOCTOR (`node runtime/scripts/doctor.mjs`, saêÂ­da 0):
```
node    ok        24.13.0
claude  ok        2.1.289   login: abra `claude` uma vez; R2 usa ele
codex   ok        0.159.2   Logged in using ChatGPT
ollama  ok        0.33.2    opcional: modelos locais grêÂ¡tis

PRONTO: siga para runtime/receitas/R1-claude-usa-codex.md
```
SELFTEST:
```
tools: 2 (listar_horarios_livres, resumo_vendas)
2026-10-06 09:00 êÂ· Dra. Ana
2026-10-06 10:00 êÂ· Dra. Ana
2026-10-06 15:00 êÂ· Dr. Bruno
TOTAL: R$ 856.00
```
OBSERVAR:
```
id        tipo        nome        estado  iniciada hêÂ¡
d6816239  background  r4-revisor  done    7 min

ver saêÂ­da: claude logs <id> êÂ· entrar: claude attach <id> êÂ· parar: claude stop <id>
```
VERIFICAR (saêÂ­da 0):
```
OK     node runtime/pontes/mcp-modelo/server.mjs --selftest
OK     node runtime/pontes/mcp-modelo/server.mjs --selftest
OK     node runtime/pontes/mcp-modelo/server.mjs --selftest
OK     node runtime/scripts/doctor.mjs

4/4 critêÂ©rios OK
```
Conta de conferêÂªncia do `TOTAL: R$ 856.00`: 10êâ18,50 + 25êâ5,20 + 40êâ5,20 + 6êâ18,50 + 12êâ18,50 = 185 + 130 + 208 + 111 + 222 = 856.

### Arquivos do kit que podem ser mostrados (conteêÂºdo real ê¢â¬â copiar do kit, nêÂ£o reescrever)

`runtime/LEIA-ME.md` (ciclo e escada), `runtime/CAPACIDADES.md` (tabela + exemplos), `runtime/POLITICA.md` (N0ê¢â¬âN4, teto por aêÂ§êÂ£o, Aprendizado), `runtime/ROTEAMENTO.md` (4 nêÂ­veis + 4 regras), `runtime/FALHAS.md` (linha real: doctor lia sêÂ³ stdout), `runtime/LIMITES.md`, `AGENTS.md`, `CLAUDE.md`, `.claude/settings.json` (deny `rm -rf`, `git push --force`, `git push -f`, `git reset --hard`; `enabledMcpjsonServers: ["ponte-modelo"]`), `.mcp.json`, `.claude/agents/{planejador,executor,revisor}.md`, `runtime/exemplos/*`, `runtime/exemplos/goal-exemplo.md`, receitas R1ê¢â¬âR6.
Mods: `runtime/mods/runtime-guarda` (colisêÂ£o + raio, ligada no kit) e `runtime/mods/runtime-painel` (opcional, `/painel`) ê¢â¬â receita `R7-guarda-e-painel.md`, provas no CHANGELOG 0.3.0.
O execuêÂ§êÂ£o-longa êÂ© citado como link `https://github.com/linnoff88-dev/execucao-longa` (êÂ© o que o kit linka).

## Mapa do curso (CONGELADO ê¢â¬â têÂ­tulos h2 dos têÂ³picos = têÂ­tulos no êÂ­ndice da trilha)

Cada mêÂ³dulo: 6 têÂ³picos, `~35 min`, nêÂ­vel entre parêÂªnteses. Emoji do card entre colchetes.

### T1 êÂ· ê°Å¸Â§Â­ Descobrir (emerald) ê¢â¬â nav "Descobrir"
- **1.1 [ê°Å¸Â§Â­] Engenharia reversa nêÂ£o êÂ© produto** ê¢â¬â "TêÂ©cnica, nêÂ£o produto" êÂ· Fundamento
  1. Veja o que os vêÂ­deos de mods mostraram
  2. Separe descoberta de produto
  3. ConheêÂ§a as vias oficiais de hoje
  4. Entenda o que êÂ© o kit
  5. Percorra o ciclo de sete etapas
  6. ConheêÂ§a a Clara, a SêÂ´nia e o mapa do curso
- **1.2 [ê°Å¸Â©Âº] Instalar e diagnosticar** ê¢â¬â "doctor diz PRONTO" êÂ· PrêÂ¡tico
  1. Confira o que vocêÂª precisa ter
  2. Clone o kit na sua mêÂ¡quina
  3. Rode o diagnêÂ³stico
  4. Leia cada linha do doctor
  5. Veja como os dois agentes leem as mesmas regras
  6. FaêÂ§a o primeiro pedido ao agente
- **1.3 [ê°Å¸ÂªÅ] A escada das vias** ê¢â¬â "A mais alta que existir" êÂ· Fundamento
  1. Suba os sete degraus da escada
  2. Entenda por que estabilidade manda
  3. Exija teste antes do "nêÂ£o dêÂ¡"
  4. Suba a escada com o ERP da SêÂ´nia
  5. Suba a escada com a agenda da Clara
  6. Suba a escada com o seu sistema
- **1.4 [ê°Å¸âÂºê¯Â¸Â] O mapa de capacidades** ê¢â¬â "Sem linha, sem uso" êÂ· PrêÂ¡tico
  1. Leia as colunas do CAPACIDADES.md
  2. Entenda as duas linhas que jêÂ¡ vêÂªm prontas
  3. Use os exemplos para copiar
  4. Preencha o mapa com o agente
  5. SêÂ³ deixe entrar linha testada
  6. Olhe o software antes de dizer impossêÂ­vel

### T2 êÂ· ê°Å¸âÅ Conectar (blue) ê¢â¬â nav "Conectar"
- **2.1 [ê°Å¸Â¤Â] Claude usa o Codex** ê¢â¬â "Uma ponte por CLI" êÂ· PrêÂ¡tico (receita R1)
  1. Entenda a ponte codex-exec
  2. Teste a ponte sozinha
  3. PeêÂ§a uma segunda opiniêÂ£o de dentro do Claude
  4. Deixe o Codex alterar arquivos
  5. Veja a polêÂ­tica recusar o perigoso
  6. Ajuste modelo, tempo e erros comuns
- **2.2 [ê°Å¸âÅ] Sua primeira ponte MCP** ê¢â¬â "Arquivo vira ferramenta" êÂ· PrêÂ¡tico (receita R3)
  1. Entenda o que êÂ© MCP
  2. ConheêÂ§a as duas ferramentas da ponte-modelo
  3. Teste a ponte sozinha
  4. Conecte a ponte ao Claude Code
  5. Use a ferramenta pelo agente
  6. Conecte a mesma ponte ao Codex
- **2.3 [ê°Å¸Ââê¯Â¸Â] A ponte do seu sistema** ê¢â¬â "Troque o CSV, mantenha a regra" êÂ· PrêÂ¡tico (R3 passo 4)
  1. Ache a exportaêÂ§êÂ£o do seu sistema
  2. Aponte a ponte para os seus arquivos
  3. Troque as colunas com a ajuda do agente
  4. Mantenha a ponte sêÂ³ de leitura
  5. Confira o resumo da SêÂ´nia na mêÂ£o
  6. Registre a ponte no CAPACIDADES.md
- **2.4 [ê°Å¸ÅÂ] Navegador com polêÂ­tica** ê¢â¬â "Ler pode, pagar nunca" êÂ· PrêÂ¡tico (receita R5)
  1. Use o navegador sêÂ³ como penêÂºltimo recurso
  2. Instale o navegador para agentes
  3. Teste sêÂ³ a leitura
  4. PeêÂ§a ao agente com limite escrito
  5. Cole as regras do navegador no AGENTS.md
  6. Lembre que login êÂ© com vocêÂª

### T3 êÂ· ê¢Å¡â¢ê¯Â¸Â Rotear e executar (purple) ê¢â¬â nav "Rotear e executar"
- **3.1 [ê°Å¸Å½Å¡ê¯Â¸Â] Modelo certo, cota rende** ê¢â¬â "Comece pelo menor" êÂ· Fundamento (ROTEAMENTO.md)
  1. Entenda por que cota nêÂ£o êÂ© dêÂ³lar
  2. Leia os quatro nêÂ­veis de modelo
  3. Comece pelo menor que resolve
  4. PeêÂ§a revisêÂ£o a outro modelo
  5. Monte time sêÂ³ quando compensa
  6. Mantenha a tabela atualizada
- **3.2 [ê°Å¸âÂ¥] Time de trêÂªs papêÂ©is** ê¢â¬â "Planeja, faz, confere" êÂ· PrêÂ¡tico (receita R2)
  1. ConheêÂ§a o planejador, o executor e o revisor
  2. Leia os arquivos dos papêÂ©is
  3. Rode o time pela tela do Claude
  4. Rode o time sem abrir a tela
  5. Use o time no seu trabalho
  6. Troque modelos e crie papêÂ©is
- **3.3 [ê°Å¸Â§Âµ] Time em segundo plano** ê¢â¬â "O Threads oficial" êÂ· PrêÂ¡tico (receita R4)
  1. Entenda a versêÂ£o oficial das sessêÂµes paralelas
  2. Marque a pasta como confiêÂ¡vel
  3. Solte as sessêÂµes em segundo plano
  4. Acompanhe com o observar
  5. Entre, leia e pare uma sessêÂ£o
  6. Junte os resultados sem estourar a cota
- **3.4 [ê°Å¸Å½Â¯] Agente longo com verificaêÂ§êÂ£o** ê¢â¬â "Pronto êÂ© prova, nêÂ£o palpite" êÂ· PrêÂ¡tico (receita R6)
  1. Entenda por que o agente acha que terminou
  2. Escreva critêÂ©rios comando ê¢â â saêÂ­da
  3. Rode o verificar no goal de exemplo
  4. Quebre um critêÂ©rio de propêÂ³sito
  5. Rode o agente atêÂ© passar
  6. Coloque portêÂµes humanos e anote falhas

### T4 êÂ· ê°Å¸âºÂ¡ê¯Â¸Â Governar e aprender (amber) ê¢â¬â nav "Governar e aprender"
- **4.1 [ê°Å¸Å¡Â¦] PolêÂ­tica de autonomia** ê¢â¬â "Prepara e pede" êÂ· Fundamento (POLITICA.md)
  1. Leia os cinco nêÂ­veis de autonomia
  2. Use o teto por tipo de aêÂ§êÂ£o
  3. Entenda por que "sempre permitir" tem teto
  4. Veja o bloqueio no Claude Code
  5. Aplique a polêÂ­tica no Codex
  6. Siga as trêÂªs regras de integraêÂ§êÂ£o
- **4.2 [ê°Å¸âÅ¡] O agente propêÂµe, vocêÂª aprova** ê¢â¬â "Regra nova sêÂ³ com seu sim" êÂ· PrêÂ¡tico
  1. Entenda por que o agente nêÂ£o muda as prêÂ³prias regras
  2. Preencha a tabela Aprendizado
  3. Promova o aprovado para as Lessons
  4. Anote cada falha em uma linha
  5. Anote o que o ambiente barrou
  6. FaêÂ§a a revisêÂ£o da semana com o agente
- **4.3 [ê°Å¸Â§Â±] Guarda e painel** ê¢â¬â "Pergunta antes do estrago" êÂ· PrêÂ¡tico (receita R7)
  1. Entenda o que êÂ© um mod do Claude Code
  2. Veja a guarda de colisêÂ£o em aêÂ§êÂ£o
  3. Prove o raio antes de apagar
  4. Leve a guarda para outro projeto
  5. Abra o painel do time
  6. Leia o cêÂ³digo antes de instalar um mod
- **4.4 [ê°Å¸Â§Âª] LaboratêÂ³rio e projeto final** ê¢â¬â "Sua ponte e seu time" êÂ· Projeto
  1. Volte êÂ  escada antes do laboratêÂ³rio
  2. Trate engenharia reversa como laboratêÂ³rio
  3. Respeite termos de uso e credenciais
  4. Escolha seu sistema e preencha o mapa
  5. Construa a ponte e rode o time
  6. Entregue com o verificar e uma liêÂ§êÂ£o aprovada

## Arquivos e montagem (NêÆO escrever `<head>`, nav nem rodapêÂ© êÂ  mêÂ£o)

Cada pêÂ¡gina êÂ© montada por `python3 scripts/montar.py` a partir de partes:
- `context/partes/` ê¢â¬â cabeêÂ§a, nav e cauda compartilhadas (NINGUêâ°M edita alêÂ©m do autor do curso).
- Corpo de mêÂ³dulo: `context/corpos/modulo-X-Y.html`. ComeêÂ§a em `<nav aria-label="Trilha de navegaêÂ§êÂ£o"` e termina no fechamento `</div>` do grid (depois de `</aside>`). Depois do corpo, opcionalmente, uma linha `<!--CHECKS-->` seguida de JS puro com as chamadas `ARCKHê.registerCheck(...)` (sem `<script>`).
- Corpo de êÂ­ndice de trilha: `context/corpos/trilhaN.html`. ComeêÂ§a em `<header` e termina depois do êÂºltimo modal.
- Primeira linha de todo corpo: `<!--TITLE: <têÂ­tulo da aba sem o sufixo> -->`.
- MêÂ³dulo-modelo (CONGELADO, sêÂ³ ler): `context/corpos/modulo-1-1.html`. êÂndice-modelo (CONGELADO): `context/corpos/trilha1.html`. Copiar padrêÂµes cortando por marcador de texto, nunca por nêÂºmero de linha.

## Regras de cada mêÂ³dulo

- 500ê¢â¬â850 linhas no HTML montado (ê¢â°Ë 330ê¢â¬â700 linhas de corpo). 6 `<section id="topico-N" data-ARCKHê-topic="modulo-X-Y#topico-N">`, EXATAMENTE 6.
- Cada seêÂ§êÂ£o: cêÂ­rculo numerado grande, h2 = têÂ­tulo do mapa acima (idêÂªntico), botêÂ£o "Tenho dêÂºvida" (`data-ARCKHê-doubt-toggle`), parêÂ¡grafos com `data-ARCKHê-block="mX-Y-tN-pK"`, botêÂ£o "Marcar como lido" no fim com `flex justify-start`.
- VARIEDADE por mêÂ³dulo: ê¢â°Â¥2 grids ê¢Åâ/ê¢Åâ ou comparaêÂ§êÂ£o, ê¢â°Â¥1 timeline (passos numerados), ê¢â°Â¥2 tip boxes (`bg-primary/10 border-primary/30`), tabela quando couber, ê¢â°Â¥1 box "ê°Å¸â â¢ Novo aqui?" definindo termo na 1êÂª apariêÂ§êÂ£o, grid de 4 mini-cards "conceitos-chave" na maioria das seêÂ§êÂµes, 1 box de alerta vermelho quando fizer sentido.
- **SVG:** ê¢â°Â¥2 SVGs inline por mêÂ³dulo (visual-first). Estilo do modelo: grid de pontos, glow `stdDeviation="1.8"` sêÂ³ na caixa-foco, `font-family="Inter,sans-serif"`, `role="img"` + `aria-label` descritivo, `class="w-full h-auto"`, **ids prefixados pelo mêÂ³dulo** (ex.: `m23-grid`, `m23b-arrow`). AnimaêÂ§êÂ£o sêÂ³ com as classes `wf-a`/`wf-flow`. Logo abaixo de cada SVG: `<p class="text-sm text-neutral-400 mb-6"><strong class="text-neutral-300">Como ler o desenho:</strong> ê¢â¬Â¦</p>`.
- **Terminal:** comando copiêÂ¡vel num code box "copy-run" (ver modelo, têÂ³pico 3): cabeêÂ§alho "ê°Å¸Å½Â¯ Objetivo: ê¢â¬Â¦", instruêÂ§êÂ£o de onde rodar, `<pre class="font-mono ê¢â¬Â¦">` com o comando REAL (sêÂ³ da tabela de comandos permitidos), rodapêÂ© "Como verificar:". SaêÂ­da real (Tier A) pode aparecer num segundo `<pre>` com rêÂ³tulo "SaêÂ­da real (05/10/2026)". Tier C: rêÂ³tulo "Resultado esperado (pela receita)" e o texto da Prova, sem fingir terminal.
- Snippet do code box de terminal (trocar a cor da trilha; T1 = emerald):
```html
      <div class="bg-dark-800 rounded-xl border border-emerald-500/30 overflow-hidden mb-6">
        <div class="px-5 py-3 bg-emerald-900/20 border-b border-emerald-500/30"><span class="text-emerald-400 font-semibold text-sm">ê°Å¸Å½Â¯ Objetivo: saber o que estêÂ¡ instalado e logado</span></div>
        <div class="p-5">
          <p class="text-sm text-neutral-400 mb-3">No terminal, dentro da pasta do kit:</p>
          <pre class="font-mono text-sm text-neutral-200 whitespace-pre-wrap bg-dark-900/60 rounded-lg p-4 border border-dark-600">node runtime/scripts/doctor.mjs</pre>
          <p class="text-xs text-neutral-500 mt-4 mb-2">SaêÂ­da real (05/10/2026, Linux):</p>
          <pre class="font-mono text-xs text-neutral-400 whitespace-pre-wrap bg-dark-900/60 rounded-lg p-4 border border-dark-600">node    ok        24.13.0
...
PRONTO: siga para runtime/receitas/R1-claude-usa-codex.md</pre>
        </div>
        <div class="px-5 py-3 bg-dark-700/40 border-t border-dark-600 text-neutral-300 text-sm"><strong class="text-emerald-400">Como verificar:</strong> a êÂºltima linha comeêÂ§a com <code>PRONTO</code>. Se aparecer <code>FALTA</code>, veja o têÂ³pico 4.</div>
      </div>
```
  Para prompt de agente, o mesmo box com "Abra <code>claude</code> na pasta do kit e cole:" e o prompt no `<pre>`.
  Para Tier B/C, troque "SaêÂ­da real" por "Resultado provado no CHANGELOG 0.x.0:" e escreva sêÂ³ o que o CHANGELOG/receita diz.
- Escapar `<` e `>` dentro de `<pre>` como `&lt;` `&gt;`. VariêÂ¡veis como `&lt;assim&gt;`.
- 1 checagem leve por mêÂ³dulo (`data-ARCKHê-check="modulo-X-Y#q1"`, 3 opêÂ§êÂµes) + `ARCKHê.registerCheck` depois de `<!--CHECKS-->`, com explicaêÂ§êÂ£o por opêÂ§êÂ£o.
- TOC lateral (`data-ARCKHê-toc`) com os 6 têÂ³picos, têÂ­tulos curtos.
- Meter do mêÂ³dulo no header (`data-ARCKHê-meter="modulo:X-Y"`, "0 de 6").
- Resumo final (5 ê¢Åâ), "PrêÂ³ximo mêÂ³dulo", botêÂµes ê¢â Â trilha / prêÂ³ximo ê¢â â. êÅ¡ltimo mêÂ³dulo da trilha aponta para `../trilhaN+1/index.html`; o 4.4 aponta para `../../index.html` ("Voltar ao inêÂ­cio").
- Breadcrumb: InêÂ­cio / Trilha N / MêÂ³dulo X.Y.

## Regras do êÂ­ndice de trilha

Copiar `context/corpos/trilha1.html`: header com gradiente + hero SVG novo (tema da trilha, ids `tNh-ê¢â¬Â¦`) + stats (4 MêÂ³dulos, 24 TêÂ³picos, ~2h20, NêÂ­vel) + meter `trilha:N` ("0 de 24"); "Mapa da trilha" (4 cards-êÂ¢ncora, subtêÂ­tulo PUNCHY = o texto entre aspas do mapa, emoji no têÂ­tulo, `~35 min`); h2 "ConteêÂºdo detalhado"; um card por mêÂ³dulo com `id="modulo-X-Y" data-ARCKHê-module data-ARCKHê-track`, meter do mêÂ³dulo, 6 têÂ³picos expansêÂ­veis (cêÂ­rculo numerado, emoji, têÂ­tulo = MESMO têÂ­tulo do h2, subtêÂ­tulo curto, 3 partes "O que êÂ© / Por que aprender / Conceitos-chave", `aria-expanded`/`aria-controls` ê¢â â `id="tN-X-Y"` com N = nêÂºmero do têÂ³pico, ex. `t3-2-4`), botêÂµes "Ver em Modal" e "Ver Completo" êÂ  esquerda (`justify-start`); navegaêÂ§êÂ£o ê¢â Â trilha anterior / prêÂ³xima trilha ê¢â â; modais com iframe (um por mêÂ³dulo).

## Cores

| Trilha | Tailwind | SVG primêÂ¡ria | claro | fill caixa-foco |
|---|---|---|---|---|
| T1 | emerald | `#34d399` | `#a7f3d0` | `#0e2018` |
| T2 | blue | `#60a5fa` | `#bfdbfe` | `#0f1b33` |
| T3 | purple | `#c084fc` | `#e9d5ff` | `#1e1233` |
| T4 | amber | `#fbbf24` | `#fde68a` | `#2a1d06` |

Ciano `#38bdf8` (claro `#bae6fd`, fill `#0b1f2e`) êÂ© sempre a secundêÂ¡ria. Vermelho de alerta: stroke `#f87171`, fill `#2a0f0f`, texto `#fca5a5`.
BotêÂ£o sêÂ³lido: `bg-<cor>-600 hover:bg-<cor>-500 text-white`.
