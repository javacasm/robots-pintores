#!/usr/bin/env python3
"""Genera index.html desde README.md con el formato de publicación de
javacasm: índice a la izquierda, versión en cabecera, tema claro/oscuro
y botones A-/A+, recordados en el navegador (como la web del curso IA)."""
import html, re, unicodedata, base64, pathlib

VERSION = "0.7.1"
FECHA = "26/12/2026"

def slug(t):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")

def inline(t):
    t = html.escape(t)
    t = re.sub(r"!\[([^\]]*)\]\((https?://[^)]+)\)", r'<img src="\2" alt="\1" loading="lazy">', t)
    def _local(m):
        p = pathlib.Path(m.group(2))
        if p.exists():
            b64 = base64.b64encode(p.read_bytes()).decode()
            return f'<img src="data:image/jpeg;base64,{b64}" alt="{m.group(1)}" loading="lazy">'
        return m.group(0)
    t = re.sub(r"!\[([^\]]*)\]\((imagenes/[^)]+)\)", _local, t)
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r'(?<![\w/"])(https?://[^\s<]+)', r'<a href="\1">\1</a>', t)
    t = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    return t

s = open("README.md").read()
lines = s.split("\n"); out = []; indice = []; i = 0; inlist = False
while i < len(lines):
    l = lines[i]
    if l.startswith("|"):
        rows = []
        while i < len(lines) and lines[i].startswith("|"):
            cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
            if not all(set(c) <= set("-: ") for c in cells):
                rows.append(cells)
            i += 1
        out.append('<div class="tabla"><table>')
        for r, row in enumerate(rows):
            tag = "th" if r == 0 else "td"
            out.append("<tr>" + "".join(f"<{tag}>{inline(c)}</{tag}>" for c in row) + "</tr>")
        out.append("</table></div>"); continue
    if l.startswith("- "):
        if not inlist: out.append("<ul>"); inlist = True
        item = l[2:]
        while i + 1 < len(lines) and lines[i+1].startswith("  ") and lines[i+1].strip():
            i += 1; item += " " + lines[i].strip()
        out.append(f"<li>{inline(item)}</li>"); i += 1; continue
    if inlist: out.append("</ul>"); inlist = False
    if l.startswith("### "):
        t = l[4:]; indice.append((3, t, slug(t)))
        out.append(f'<h3 id="{slug(t)}">{inline(t)}</h3>')
    elif l.startswith("## "):
        t = l[3:]; indice.append((2, t, slug(t)))
        out.append(f'<h2 id="{slug(t)}">{inline(t)}</h2>')
    elif l.startswith("# "):
        pass
    elif l.strip() and not l.startswith("Versión"):
        p = l.strip()
        while i + 1 < len(lines) and lines[i+1].strip() and not lines[i+1].startswith(("#", "- ", "|")):
            i += 1; p += " " + lines[i].strip()
        out.append(f"<p>{inline(p)}</p>")
    i += 1
if inlist: out.append("</ul>")

nav = "\n".join(
    f'<a class="n{n}" href="#{a}">{html.escape(t)}</a>' for n, t, a in indice)

page = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Catálogo de robots pintores y escribientes</title>
<style>
:root{{--fondo:#fdfbf7;--texto:#22201c;--acento:#1d6fb8;--borde:#ddd5c7;--tarjeta:#fff;--cab:#f3eee3}}
html.oscuro{{--fondo:#17181c;--texto:#ece9e2;--acento:#7cc0f5;--borde:#3a3d46;--tarjeta:#1f2127;--cab:#1f2127}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--fondo);color:var(--texto);font-family:system-ui,sans-serif;line-height:1.55}}
header{{position:sticky;top:0;z-index:10;background:var(--cab);border-bottom:1px solid var(--borde);
 display:flex;align-items:center;gap:.6rem;padding:.5rem 1rem;flex-wrap:wrap}}
header .titulo{{font-weight:700;margin-right:auto}}
header button{{background:var(--tarjeta);color:var(--texto);border:1px solid var(--borde);
 border-radius:8px;padding:.35rem .7rem;font-size:1rem;cursor:pointer}}
.version{{color:var(--acento);font-weight:600}}
.layout{{display:flex;max-width:1200px;margin:auto}}
nav{{width:260px;flex:none;padding:1rem;position:sticky;top:3.2rem;height:calc(100vh - 3.2rem);overflow:auto}}
nav a{{display:block;color:var(--texto);text-decoration:none;padding:.25rem .4rem;border-radius:6px}}
nav a:hover{{background:var(--tarjeta);color:var(--acento)}}
nav a.n2{{font-weight:700;margin-top:.8rem}} nav a.n3{{padding-left:1.1rem;font-size:.92em}}
main{{flex:1;min-width:0;padding:0 1.2rem 3rem}}
h2{{border-bottom:2px solid var(--borde);padding-bottom:.3rem;margin-top:2.2rem;scroll-margin-top:4rem}}
h3{{background:var(--tarjeta);border:1px solid var(--borde);border-radius:10px;padding:.7rem 1rem;margin-top:1.6rem;scroll-margin-top:4rem}}
a{{color:var(--acento);overflow-wrap:anywhere}}
.tabla{{overflow-x:auto}} table{{border-collapse:collapse;width:100%;font-size:.9rem}}
th,td{{border:1px solid var(--borde);padding:.45rem .6rem;text-align:left;vertical-align:top}}
th{{background:var(--tarjeta)}}
main img{{max-width:100%;height:auto;border-radius:10px;border:1px solid var(--borde)}}
footer{{text-align:center;padding:1.5rem 1rem;border-top:1px solid var(--borde)}}
#indice-btn{{display:none}}
@media (max-width:760px){{
 nav{{display:none;position:fixed;left:0;top:3.2rem;z-index:9;background:var(--fondo);
  border-right:1px solid var(--borde);width:78vw;max-width:300px}}
 nav.abierto{{display:block}} #indice-btn{{display:inline-block}}
}}
</style></head><body>
<header>
<button id="indice-btn" aria-label="Índice">☰</button>
<span class="titulo">✏️🤖 Robots pintores</span>
<span class="version">v{VERSION}</span>
<button id="menos" aria-label="Reducir tamaño">A−</button>
<button id="mas" aria-label="Ampliar tamaño">A+</button>
<button id="tema" aria-label="Cambiar tema">🌙</button>
</header>
<div class="layout">
<nav id="indice">{nav}</nav>
<main>
<h1>Catálogo de robots pintores y escribientes</h1>
<p>Diez diseños que dibujan o escriben con bolígrafo, con crédito y enlace a cada creador.
<a href="https://github.com/javacasm/robots-pintores">Repositorio en GitHub</a></p>
{chr(10).join(out)}
</main></div>
<footer>Texto de Jose Antonio Vacas (@javacasm), CC BY-SA 4.0 · v{VERSION} · {FECHA}.
Cada robot conserva la licencia de su creador.</footer>
<script>
const raiz=document.documentElement;
let tema=localStorage.getItem('robots-tema')||
 (matchMedia('(prefers-color-scheme: dark)').matches?'oscuro':'claro');
let escala=parseFloat(localStorage.getItem('robots-escala')||'1');
function aplica(){{
 raiz.classList.toggle('oscuro',tema==='oscuro');
 document.getElementById('tema').textContent=tema==='oscuro'?'☀️':'🌙';
 raiz.style.fontSize=(16*escala)+'px';
 localStorage.setItem('robots-tema',tema);
 localStorage.setItem('robots-escala',escala);
}}
document.getElementById('tema').onclick=()=>{{tema=tema==='oscuro'?'claro':'oscuro';aplica();}};
document.getElementById('mas').onclick=()=>{{escala=Math.min(1.4,+(escala+0.1).toFixed(2));aplica();}};
document.getElementById('menos').onclick=()=>{{escala=Math.max(0.8,+(escala-0.1).toFixed(2));aplica();}};
const nav=document.getElementById('indice');
document.getElementById('indice-btn').onclick=()=>nav.classList.toggle('abierto');
nav.addEventListener('click',e=>{{if(e.target.tagName==='A')nav.classList.remove('abierto');}});
aplica();
</script></body></html>"""
open("index.html", "w").write(page)
print("index.html", len(page), "entradas índice", len(indice))
