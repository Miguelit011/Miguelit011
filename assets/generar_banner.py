"""Genera assets/banner-matrix.svg: lluvia digital estilo Matrix con el nombre en el centro.

El SVG solo usa animaciones CSS, que GitHub sí reproduce en las imágenes del README
(no admite JavaScript). Para cambiar colores o densidad, toca las constantes y ejecuta:

    python assets/generar_banner.py
"""

import random
from pathlib import Path

ANCHO, ALTO = 1000, 260
SEMILLA = 11

# Paleta (azules del README). Para un Matrix clásico en verde, prueba:
# CABEZA="#eafff0", BRILLO="#5dff8f", COLA="#00c853", FONDO_1="#020a04", FONDO_2="#06210f"
CABEZA = "#eaf4ff"
BRILLO = "#7cc4ff"
COLA = "#1f6feb"
FONDO_1 = "#030915"
FONDO_2 = "#0b2545"

NOMBRE = "Miguel Ángel Campón"
SUBTITULO = "Graduado en Ingeniería Informática · Ingeniería del Software"
PROMPT = "&gt; whoami"

GLIFOS = [chr(c) for c in range(0xFF66, 0xFF9E)] + list("0123456789") + list("Z:=+*¦")

# Capas: (tamaño de fuente, separación entre columnas, opacidad, rango de duración en s)
CAPAS = [
    (11, 14, 0.35, (9.0, 14.0)),   # fondo, lenta y tenue
    (15, 20, 0.85, (4.5, 8.5)),    # primer plano
]

rnd = random.Random(SEMILLA)


def gota(x, tam, opacidad, durs):
    paso = round(tam * 1.15, 2)
    largo = rnd.randint(7, 18)
    dur = rnd.uniform(*durs)
    retraso = -rnd.uniform(0, dur)
    partes = []
    for i in range(largo):
        y = round(i * paso, 2)
        g = rnd.choice(GLIFOS)
        if i == largo - 1:
            partes.append(f'<tspan x="{x}" y="{y}" fill="{CABEZA}" class="h">{g}</tspan>')
        elif i == largo - 2:
            partes.append(f'<tspan x="{x}" y="{y}" fill="{BRILLO}">{g}</tspan>')
        else:
            op = round(0.12 + 0.75 * (i + 1) / largo, 2)
            partes.append(f'<tspan x="{x}" y="{y}" fill="{COLA}" fill-opacity="{op}">{g}</tspan>')
    estilo = (
        f"--s:{-largo * paso:.0f}px;--d:{ALTO:.0f}px;animation-duration:{dur:.2f}s;"
        f"animation-delay:{retraso:.2f}s;opacity:{opacidad}"
    )
    # Posición inicial (sin animación) por encima del borde, para el modo de movimiento reducido.
    return (
        f'<text class="r" style="{estilo};font-size:{tam}px" '
        f'transform="translate(0,{-largo * paso:.0f})">{"".join(partes)}</text>'
    )


def lluvia():
    elementos = []
    for tam, sep, opacidad, durs in CAPAS:
        x = rnd.uniform(0, sep)
        while x < ANCHO:
            elementos.append(gota(round(x, 1), tam, opacidad, durs))
            if rnd.random() < 0.45:  # segunda gota en la misma columna
                elementos.append(gota(round(x, 1), tam, opacidad, durs))
            x += sep
    return "\n    ".join(elementos)


def chispas(n=45):
    """Glifos sueltos que parpadean, para dar textura."""
    out = []
    for _ in range(n):
        x, y = rnd.uniform(10, ANCHO - 10), rnd.uniform(15, ALTO - 5)
        dur = rnd.uniform(1.5, 4.0)
        out.append(
            f'<text x="{x:.0f}" y="{y:.0f}" class="c" '
            f'style="animation-duration:{dur:.2f}s;animation-delay:{-rnd.uniform(0, dur):.2f}s">'
            f"{rnd.choice(GLIFOS)}</text>"
        )
    return "\n    ".join(out)


SVG = f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ANCHO} {ALTO}" width="{ANCHO}" height="{ALTO}" role="img" aria-label="{NOMBRE} · {SUBTITULO}">
  <title>{NOMBRE} · {SUBTITULO}</title>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{FONDO_1}"/>
      <stop offset="1" stop-color="{FONDO_2}"/>
    </linearGradient>
    <radialGradient id="foco" cx="0.5" cy="0.54" r="0.5" gradientTransform="matrix(1 0 0 0.62 0 0.2)">
      <stop offset="0" stop-color="{FONDO_1}" stop-opacity="0.92"/>
      <stop offset="0.55" stop-color="{FONDO_1}" stop-opacity="0.7"/>
      <stop offset="1" stop-color="{FONDO_1}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="bordes" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{FONDO_1}" stop-opacity="0.9"/>
      <stop offset="0.12" stop-color="{FONDO_1}" stop-opacity="0"/>
      <stop offset="0.85" stop-color="{FONDO_1}" stop-opacity="0"/>
      <stop offset="1" stop-color="{FONDO_1}" stop-opacity="0.9"/>
    </linearGradient>
    <pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse">
      <rect width="4" height="1" fill="#ffffff" fill-opacity="0.035"/>
    </pattern>
    <!-- Texto nítido: sombra oscura ajustada para separarlo de la lluvia y un aura azul tenue y lejana -->
    <filter id="nitido" x="-20%" y="-80%" width="140%" height="260%">
      <feGaussianBlur in="SourceAlpha" stdDeviation="14" result="aura"/>
      <feFlood flood-color="{COLA}" flood-opacity="0.35"/>
      <feComposite in2="aura" operator="in" result="auraColor"/>
      <feGaussianBlur in="SourceAlpha" stdDeviation="2.5" result="sombra"/>
      <feFlood flood-color="{FONDO_1}" flood-opacity="1"/>
      <feComposite in2="sombra" operator="in" result="sombraColor"/>
      <feMerge>
        <feMergeNode in="auraColor"/><feMergeNode in="sombraColor"/><feMergeNode in="sombraColor"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <filter id="glowSuave" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="2" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="marco"><rect width="{ANCHO}" height="{ALTO}" rx="16"/></clipPath>
  </defs>
  <style>
    text {{ font-family: "MS Gothic", "Osaka-Mono", "Noto Sans Mono CJK JP", "Consolas", monospace; }}
    .r {{ animation-name: caer; animation-timing-function: linear; animation-iteration-count: infinite; }}
    @keyframes caer {{ from {{ transform: translateY(var(--s)); }} to {{ transform: translateY(var(--d)); }} }}
    .h {{ filter: url(#glowSuave); }}
    .c {{ fill: {BRILLO}; font-size: 12px; animation: parpadeo linear infinite; }}
    @keyframes parpadeo {{ 0%, 70%, 100% {{ opacity: 0; }} 75% {{ opacity: 0.8; }} 90% {{ opacity: 0.15; }} }}
    .nombre {{ font-family: "Segoe UI", "Helvetica Neue", Arial, sans-serif; font-weight: 800; font-size: 50px;
              fill: #ffffff; letter-spacing: 1px; animation: entrar 1.6s ease-out both; }}
    @keyframes entrar {{ 0% {{ opacity: 0; transform: translateY(8px); }} 100% {{ opacity: 1; transform: none; }} }}
    .glitch {{ font-family: "Segoe UI", "Helvetica Neue", Arial, sans-serif; font-weight: 800; font-size: 50px;
              letter-spacing: 1px; opacity: 0; animation: glitch 7s steps(1) infinite; }}
    .g1 {{ fill: #22d3ee; }}
    .g2 {{ fill: #6366f1; animation-delay: 0.05s; }}
    @keyframes glitch {{
      0%, 88%, 100% {{ opacity: 0; transform: none; }}
      89% {{ opacity: 0.8; transform: translate(-5px, 1px); }}
      90% {{ opacity: 0.7; transform: translate(4px, -2px); }}
      91% {{ opacity: 0; transform: none; }}
      93% {{ opacity: 0.6; transform: translate(3px, 2px); }}
      94% {{ opacity: 0; }}
    }}
    .mono {{ font-family: "Fira Code", "Cascadia Code", Consolas, "Courier New", monospace; }}
    .prompt {{ fill: #22d3ee; font-size: 16px; animation: entrar 1s ease-out both; }}
    .sub {{ fill: #a9cdfa; font-size: 17px; animation: entrar 1.6s 0.5s ease-out both; }}
    .cursor {{ fill: #22d3ee; animation: cursor 1s steps(1) infinite; }}
    @keyframes cursor {{ 50% {{ opacity: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{
      .r, .c, .glitch, .cursor, .nombre, .prompt, .sub {{ animation: none; }}
    }}
  </style>

  <g clip-path="url(#marco)">
    <rect width="{ANCHO}" height="{ALTO}" fill="url(#bg)"/>
    {chispas()}
    {lluvia()}
    <rect width="{ANCHO}" height="{ALTO}" fill="url(#bordes)"/>
    <rect width="{ANCHO}" height="{ALTO}" fill="url(#foco)"/>

    <text x="{ANCHO // 2}" y="88" text-anchor="middle" class="mono prompt">{PROMPT}<tspan class="cursor">▌</tspan></text>
    <g filter="url(#nitido)">
      <text x="{ANCHO // 2}" y="148" text-anchor="middle" class="glitch g1">{NOMBRE}</text>
      <text x="{ANCHO // 2}" y="148" text-anchor="middle" class="glitch g2">{NOMBRE}</text>
      <text x="{ANCHO // 2}" y="148" text-anchor="middle" class="nombre">{NOMBRE}</text>
    </g>
    <text x="{ANCHO // 2}" y="190" text-anchor="middle" class="mono sub" filter="url(#nitido)">{SUBTITULO}</text>

    <rect width="{ANCHO}" height="{ALTO}" fill="url(#scan)"/>
  </g>
  <rect x="0.5" y="0.5" width="{ANCHO - 1}" height="{ALTO - 1}" rx="16" fill="none" stroke="{COLA}" stroke-opacity="0.35"/>
</svg>
"""

destino = Path(__file__).with_name("banner-matrix.svg")
destino.write_text(SVG, encoding="utf-8")
print(f"Generado {destino} ({destino.stat().st_size / 1024:.0f} KB)")
