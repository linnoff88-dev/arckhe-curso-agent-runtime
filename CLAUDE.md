# CLAUDE.md â€” curso-agent-runtime

Curso "ARCKHÉ Agent Runtime â€” faÃ§a qualquer IA usar qualquer ferramenta" no formato `formato-curso-v2` (4 trilhas Ã— 4 mÃ³dulos Ã— 6 tÃ³picos). courseId `agrt`. Ensina a usar o kit `linnoff88-dev/ARCKHÉ-agent-runtime`.

- Regras, mapa congelado e lista de comandos permitidos: `context/SPEC.md`. Todo comando do curso tem de existir no kit e ter prova (CHANGELOG do kit).
- As pÃ¡ginas PT sÃ£o **montadas**: edite `context/corpos/*.html` e rode `python3 scripts/montar.py` e `python3 scripts/lint.py` (precisa `LINT OK`). NÃ£o edite `curso/**/*.html` nem `index.html` Ã  mÃ£o (sÃ£o sobrescritos).
- CabeÃ§a, nav e scripts comuns: `context/partes/` + `scripts/montar.py`. O manifesto sai do `TRILHAS` do montar.py.
- Ordem ao mudar conteÃºdo: `montar.py` â†’ `lint.py` â†’ tradutor (ele tambÃ©m injeta o seletor PT/EN/ES e hreflang nas pÃ¡ginas PT, que o montar apaga). Depois da traduÃ§Ã£o, conferir nomes prÃ³prios: o tradutor jÃ¡ trocou `ponte-modelo` por "model bridge"/"puente-modelo" (corrigido no HTML e no cache `i18n/`).
- EN/ES: `en/` e `es/`, gerados por `~/projetos/wifi/scripts/traduz-pagina-codex.py` (Codex pela assinatura, `gpt-6-luna`), cache em `i18n/`. Depois de mudar o PT, rodar de novo o tradutor (sÃ³ reenvia texto novo).
- Sem API externa sem autorizaÃ§Ã£o explÃ­cita.
- Conta git: `linnoff88-dev <linnoff88-dev@gmail.com>`. Publicar = push; GitHub Pages serve da raiz (main).

## Self-learning

When I correct you, or you catch yourself making a mistake: before continuing, add the lesson as a one-line rule under ## Lessons, so it never happens again.

## Lessons

- Agentes paralelos copiam dos modelos congelados (`context/corpos/modulo-1-1.html`, `trilha1.html`) por marcador de texto, nunca por nÃºmero de linha; ninguÃ©m edita o modelo durante o lote.
