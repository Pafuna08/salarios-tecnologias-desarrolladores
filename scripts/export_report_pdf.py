"""Exporta reports/analytical_report.md a reports/analytical_report.pdf.

Convierte el Markdown a HTML con mistune (ya instalado como dependencia de nbconvert) y lo imprime
a PDF con Microsoft Edge o Google Chrome en modo headless, que respetan las imágenes y las tablas.

Uso (desde la raíz del proyecto, con el entorno activo):
    python scripts/export_report_pdf.py
"""

import shutil
import subprocess
import sys
from pathlib import Path

import mistune

RAIZ = Path(__file__).resolve().parent.parent
ORIGEN = RAIZ / 'reports' / 'analytical_report.md'
DESTINO = RAIZ / 'reports' / 'analytical_report.pdf'

NAVEGADORES = [
    r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
    r'C:\Program Files\Microsoft\Edge\Application\msedge.exe',
    r'C:\Program Files\Google\Chrome\Application\chrome.exe',
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',
]
NOMBRES_EN_PATH = ['msedge', 'google-chrome', 'chromium', 'chromium-browser', 'chrome']

ESTILO = """
@page { size: A4; margin: 2cm 1.8cm; }
body { font-family: 'Segoe UI', Arial, sans-serif; font-size: 10.5pt; line-height: 1.45; color: #1a1a1a; }
h1 { font-size: 20pt; margin: 0 0 0.4em; }
h2 { font-size: 14pt; margin-top: 1.4em; border-bottom: 1px solid #ccc; padding-bottom: 0.15em; }
h3 { font-size: 12pt; margin-top: 1.1em; }
table { border-collapse: collapse; width: 100%; margin: 0.6em 0; font-size: 9pt; page-break-inside: avoid; }
th, td { border: 1px solid #bbb; padding: 3px 6px; vertical-align: top; }
th { background: #eef2f7; }
img { max-width: 100%; display: block; margin: 0.3em auto; page-break-inside: avoid; }
p:has(> img) { page-break-inside: avoid; }
code { font-family: Consolas, monospace; font-size: 9pt; background: #f4f4f4; padding: 0 2px; }
a { color: #1f4e9c; text-decoration: none; }
hr { border: none; border-top: 1px solid #ccc; }
p.ref { padding-left: 2.2em; text-indent: -2.2em; margin: 0.35em 0; }   /* sangría francesa (APA) */
"""


def buscar_navegador():
    for ruta in NAVEGADORES:
        if Path(ruta).exists():
            return ruta
    for nombre in NOMBRES_EN_PATH:
        if shutil.which(nombre):
            return shutil.which(nombre)
    return None


def main():
    markdown = mistune.create_markdown(plugins=['table', 'strikethrough'])
    cuerpo = markdown(ORIGEN.read_text(encoding='utf-8'))
    # Las entradas de la lista de referencias llevan sangría francesa, como pide APA
    inicio, _, referencias = cuerpo.partition('<h2>10. Referencias</h2>')
    if referencias:
        cuerpo = inicio + '<h2>10. Referencias</h2>' + referencias.replace('<p>', '<p class="ref">')
    html = (f'<!doctype html><html lang="es"><head><meta charset="utf-8">'
            f'<title>Informe analítico</title><style>{ESTILO}</style></head><body>{cuerpo}</body></html>')

    temporal = ORIGEN.with_name('_analytical_report_tmp.html')   # junto al .md para que las figuras se encuentren
    temporal.write_text(html, encoding='utf-8')
    navegador = buscar_navegador()
    if navegador is None:
        temporal.unlink()
        sys.exit('No se encontró Microsoft Edge ni Google Chrome para imprimir el PDF.')
    try:
        subprocess.run([navegador, '--headless', '--disable-gpu', '--no-pdf-header-footer',
                        '--print-to-pdf-no-header', f'--print-to-pdf={DESTINO}', temporal.as_uri()],
                       check=True, capture_output=True, timeout=180)
    finally:
        temporal.unlink(missing_ok=True)
    print(f'PDF generado: {DESTINO.relative_to(RAIZ)} ({DESTINO.stat().st_size / 1e6:.1f} MB)')


if __name__ == '__main__':
    main()
