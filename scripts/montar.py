#!/usr/bin/env python3
"""Monta as pêÂ¡ginas PT do curso a partir de context/partes (cabeêÂ§a, nav, scripts) e context/corpos.

Uso: python3 scripts/montar.py            # monta tudo que tiver corpo
NêÂ£o chama rede nem modelo. A landing (index.html da raiz) êÂ© escrita êÂ  mêÂ£o e sêÂ³ recebe o manifesto.
"""
import json, re, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PARTES = RAIZ / 'context' / 'partes'
CORPOS = RAIZ / 'context' / 'corpos'
NOME = 'ARCKHê Agent Runtime'

TRILHAS = [
    ('1', 'Descobrir', 'emerald', [
        ('1-1', 'Engenharia reversa nêÂ£o êÂ© produto'), ('1-2', 'Instalar e diagnosticar'),
        ('1-3', 'A escada das vias'), ('1-4', 'O mapa de capacidades')]),
    ('2', 'Conectar', 'blue', [
        ('2-1', 'Claude usa o Codex'), ('2-2', 'Sua primeira ponte MCP'),
        ('2-3', 'A ponte do seu sistema'), ('2-4', 'Navegador com polêÂ­tica')]),
    ('3', 'Rotear e executar', 'purple', [
        ('3-1', 'Modelo certo, cota rende'), ('3-2', 'Time de trêÂªs papêÂ©is'),
        ('3-3', 'Time em segundo plano'), ('3-4', 'Agente longo com verificaêÂ§êÂ£o')]),
    ('4', 'Governar e aprender', 'amber', [
        ('4-1', 'PolêÂ­tica de autonomia'), ('4-2', 'O agente propêÂµe, vocêÂª aprova'),
        ('4-3', 'Guarda e painel'), ('4-4', 'LaboratêÂ³rio e projeto final')]),
]

DESC = ('Curso gratuito do ARCKHê AI: use o kit ARCKHê Agent Runtime para fazer Claude Code e Codex '
        'descobrirem, conectarem e usarem as ferramentas que vocêÂª jêÂ¡ tem, pela via mais estêÂ¡vel e com regras claras.')


BACKLINKS = ('<p class="mt-2"><a href="https://www.ARCKHê AI/aprender-inteligencia-artificial/" class="underline">Guia: como aprender inteligêÂªncia artificial</a>'
             ' êÂ· <a href="https://www.ARCKHê AI/cursos/" class="underline">Todos os cursos</a></p>\n      ')

CONTINUAR = '''  <script>
    // "Continuar de onde parei": lêÂª o êÂºltimo mêÂ³dulo visitado (gravado pelo learn.js)
    (function () {
      try {
        var meta = JSON.parse(localStorage.getItem('ARCKHê.agrt.meta') || '{}');
        var href = meta && meta.lastModuleHref;
        var m = href && String(href).match(/curso\\/trilha\\d+\\/modulo-\\d+-\\d+\\.html/);
        if (!m) return;
        var anchor = meta.lastTopicAnchor && String(meta.lastTopicAnchor).split('#')[1];
        var a = document.getElementById('continuar');
        a.href = m[0] + (anchor ? '#' + anchor : '');
        a.classList.remove('hidden'); a.classList.add('inline-flex');
      } catch (e) {}
    })();
  </script>
'''


def manifesto():
    return json.dumps({'course': 'agrt', 'tracks': [
        {'n': n, 'title': t, 'modules': [
            {'id': mid, 'title': mt, 'topics': 6, 'href': f'curso/trilha{n}/modulo-{mid}.html'} for mid, mt in mods]}
        for n, t, _, mods in TRILHAS]}, ensure_ascii=False, separators=(',', ':'))


def head(titulo, root):
    h = (PARTES / 'head.html').read_text(encoding='utf-8')
    return (h.replace('{{TITLE}}', titulo).replace('{{DESC}}', DESC)
             .replace('{{ROOT}}', root).replace('{{MANIFEST}}', manifesto()))


def nav(root, ativa):
    """root = prefixo atêÂ© a raiz ('' na landing, '../../' nas pêÂ¡ginas de curso). ativa = '1'..'4' ou None."""
    links = []
    for n, t, cor, _ in TRILHAS:
        if ativa is None:
            href = f'curso/trilha{n}/index.html'
        elif n == ativa:
            href = 'index.html'
        else:
            href = f'../trilha{n}/index.html'
        cls = (f'text-{cor}-400 bg-{cor}-500/10' if n == ativa
               else f'text-neutral-400 hover:text-{cor}-400 hover:bg-{cor}-500/10 transition-colors')
        links.append(f'''          <a href="{href}" class="px-1.5 sm:px-2.5 py-1.5 rounded-lg text-sm font-semibold {cls}">
            <span class="xl:hidden">T{n}</span><span class="hidden xl:inline">{t}</span>
          </a>''')
    return f'''<body class="bg-dark-900 text-neutral-100 min-h-screen">
  <a href="#conteudo" class="sr-only focus:not-sr-only focus:absolute focus:top-2 focus:left-2 focus:z-[60] focus:px-4 focus:py-2 focus:bg-primary focus:text-black focus:rounded-lg">Pular para o conteêÂºdo</a>

  <nav class="sticky top-0 z-50 bg-dark-900/95 backdrop-blur-sm border-b border-dark-600">
    <div class="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex justify-between items-center h-14">
        <div class="flex items-center space-x-1.5 sm:space-x-3">
          <a href="{root}index.html" class="flex items-center space-x-2 text-yellow-400 hover:text-yellow-300">
            <span class="text-2xl">ê°Å¸âÅ</span>
            <span class="font-bold text-lg hidden lg:inline">Agent Runtime</span>
          </a>
          <span class="text-neutral-600 hidden sm:inline">|</span>
          <a href="https://ARCKHê AI" target="_blank" class="text-sky-400 hover:text-sky-300 text-sm font-medium">ARCKHê AI</a>
          <span class="text-neutral-600">-</span>
          <a href="https://ARCKHê.pro" target="_blank" class="text-amber-700 hover:text-amber-600 dark:text-slate-300 dark:hover:text-slate-200 text-sm font-medium">PRO</a>
        </div>
        <div class="flex items-center sm:space-x-1">
''' + '\n'.join(links) + '\n' + (PARTES / 'nav-direita.html').read_text(encoding='utf-8')


def cauda(root, checks='', landing=False):
    footer = f'''
  <footer class="border-t border-dark-600 py-8 mt-16">
    <div class="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 text-center text-neutral-500 text-sm">
      <p>{NOME} êÂ· 2026 | <a href="https://ARCKHê AI" target="_blank" class="text-sky-400 hover:text-sky-300">ARCKHê AI</a> - <a href="https://ARCKHê.pro" target="_blank" class="text-amber-700 hover:text-amber-600 dark:text-slate-300 dark:hover:text-slate-200">PRO</a></p>
      {BACKLINKS if landing else ''}<p class="mt-2 text-xs">Kit usado no curso: <a href="https://github.com/linnoff88-dev/ARCKHê-agent-runtime" target="_blank" class="text-sky-400 hover:text-sky-300">github.com/linnoff88-dev/ARCKHê-agent-runtime</a></p>
    </div>
  </footer>

'''
    s = footer + (PARTES / 'scripts-nucleo.html').read_text(encoding='utf-8')
    if landing:
        s += CONTINUAR
    s += f'''  <script src="{root}assets/learn.js"></script>
  <script>
    if (window.ARCKHê && typeof window.ARCKHê.init === 'function') {{ window.ARCKHê.init(); }}
  </script>
'''
    if checks.strip():
        s += f'''  <script>
    window.addEventListener('DOMContentLoaded', function () {{
      if (window.ARCKHê && ARCKHê.registerCheck) {{
{checks.rstrip()}
      }}
    }});
  </script>
'''
    return s + '</body>\n</html>\n'


def ler_corpo(p):
    txt = p.read_text(encoding='utf-8')
    m = re.match(r'\s*<!--TITLE:\s*(.*?)\s*-->\s*\n', txt)
    if not m:
        sys.exit(f'{p}: primeira linha precisa ser <!--TITLE: ... -->')
    txt = txt[m.end():]
    corpo, _, checks = txt.partition('<!--CHECKS-->')
    return m.group(1), corpo.rstrip() + '\n', checks


def montar():
    feitos = 0
    for n, t, _, mods in TRILHAS:
        pasta = RAIZ / 'curso' / f'trilha{n}'
        pasta.mkdir(parents=True, exist_ok=True)
        alvos = [(CORPOS / f'trilha{n}.html', pasta / 'index.html')]
        alvos += [(CORPOS / f'modulo-{mid}.html', pasta / f'modulo-{mid}.html') for mid, _ in mods]
        for corpo_p, saida in alvos:
            if not corpo_p.exists():
                continue
            titulo, corpo, checks = ler_corpo(corpo_p)
            html = head(f'{titulo} | {NOME}', '../../') + nav('../../', n) + '\n' + corpo + cauda('../../', checks)
            saida.write_text(html, encoding='utf-8')
            feitos += 1
    land = CORPOS / 'landing.html'
    if land.exists():
        titulo, corpo, _ = ler_corpo(land)
        html = head(titulo, '') + nav('', None) + '\n' + corpo + cauda('', '', landing=True)
        (RAIZ / 'index.html').write_text(html, encoding='utf-8')
        feitos += 1
    print(f'montadas: {feitos} pêÂ¡ginas')


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'partes-landing':
        # imprime cabeêÂ§a e nav da landing para colar ao escrever a landing êÂ  mêÂ£o
        print(head(f'{NOME} ê¢â¬â faêÂ§a qualquer IA usar qualquer ferramenta | ARCKHê AI', '') + nav('', None))
    else:
        montar()
