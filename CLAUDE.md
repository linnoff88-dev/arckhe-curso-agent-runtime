# CLAUDE.md ê¢â¬â curso-agent-runtime

Curso "ARCKHÉ Agent Runtime ê¢â¬â faêÂ§a qualquer IA usar qualquer ferramenta" no formato `formato-curso-v2` (4 trilhas êâ 4 mêÂ³dulos êâ 6 têÂ³picos). courseId `agrt`. Ensina a usar o kit `linnoff88-dev/arckhe-inema-agent-runtime`.

- Regras, mapa congelado e lista de comandos permitidos: `context/SPEC.md`. Todo comando do curso tem de existir no kit e ter prova (CHANGELOG do kit).
- As pêÂ¡ginas PT sêÂ£o **montadas**: edite `context/corpos/*.html` e rode `python3 scripts/montar.py` e `python3 scripts/lint.py` (precisa `LINT OK`). NêÂ£o edite `curso/**/*.html` nem `index.html` êÂ  mêÂ£o (sêÂ£o sobrescritos).
- CabeêÂ§a, nav e scripts comuns: `context/partes/` + `scripts/montar.py`. O manifesto sai do `TRILHAS` do montar.py.
- Ordem ao mudar conteêÂºdo: `montar.py` ê¢â â `lint.py` ê¢â â tradutor (ele tambêÂ©m injeta o seletor PT/EN/ES e hreflang nas pêÂ¡ginas PT, que o montar apaga). Depois da traduêÂ§êÂ£o, conferir nomes prêÂ³prios: o tradutor jêÂ¡ trocou `ponte-modelo` por "model bridge"/"puente-modelo" (corrigido no HTML e no cache `i18n/`).
- EN/ES: `en/` e `es/`, gerados por `~/projetos/wifi/scripts/traduz-pagina-codex.py` (Codex pela assinatura, `gpt-6-luna`), cache em `i18n/`. Depois de mudar o PT, rodar de novo o tradutor (sêÂ³ reenvia texto novo).
- Sem API externa sem autorizaêÂ§êÂ£o explêÂ­cita.
- Conta git: `linnoff88-dev <linnoff88-dev@gmail.com>`. Publicar = push; GitHub Pages serve da raiz (main).

## Self-learning

When I correct you, or you catch yourself making a mistake: before continuing, add the lesson as a one-line rule under ## Lessons, so it never happens again.

## Lessons

- Agentes paralelos copiam dos modelos congelados (`context/corpos/modulo-1-1.html`, `trilha1.html`) por marcador de texto, nunca por nêÂºmero de linha; ninguêÂ©m edita o modelo durante o lote.
