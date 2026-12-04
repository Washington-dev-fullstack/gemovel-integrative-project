"""Gera as imagens do README em docs/readme: o banner, a faixa de identidade e o divisor.

O GitHub mostra o SVG como imagem e não carrega arquivos de fora, então as fontes de frontend/estaticos/fontes
vão embutidas em base64, com os mesmos pesos de fontes.css. Rode da raiz do projeto:
python ferramentas/gerar_imagens_readme.py"""
import base64
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FONTES = RAIZ / "frontend" / "estaticos" / "fontes"
SAIDA = RAIZ / "docs" / "readme"

# Nome usado no CSS dos SVGs, arquivo da fonte e pesos.
EMBUTIDAS = (("Newsreader", "newsreader-latin-opsz-500-normal.woff2", "500"),
             ("Geist", "geist-latin-wght-normal.woff2", "100 900"),
             ("GeistMono", "geist-mono-latin-wght-normal.woff2", "100 900"))


def fontes():
    regras = []
    for nome, arquivo, peso in EMBUTIDAS:
        dados = base64.b64encode((FONTES / arquivo).read_bytes()).decode("ascii")
        regras.append(f"@font-face{{font-family:'{nome}';src:url(data:font/woff2;base64,{dados}) format('woff2');"
                      f"font-weight:{peso};}}")
    return "".join(regras)


BANNER = r"""<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="520" viewBox="0 0 1280 520" role="img" aria-label="Gemóvel: gestão de imóveis de temporada">
<defs>
<style>@@FONTES@@
.marca{font-family:'Newsreader','Iowan Old Style','Palatino Linotype',Palatino,Georgia,serif;font-weight:500;font-optical-sizing:auto}
.texto{font-family:'Geist',system-ui,sans-serif}
.mono{font-family:'GeistMono',ui-monospace,monospace;letter-spacing:.18em}
</style>
<linearGradient id="prisma" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#a6f4ff"/><stop offset=".35" stop-color="#cdbcff"/>
<stop offset=".7" stop-color="#ffb8e3"/><stop offset="1" stop-color="#ffe2a6"/></linearGradient>
<linearGradient id="prisma-h" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="#a6f4ff"/><stop offset=".35" stop-color="#cdbcff"/>
<stop offset=".7" stop-color="#ffb8e3"/><stop offset="1" stop-color="#ffe2a6"/></linearGradient>
<linearGradient id="corpo" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#2a2833"/><stop offset="1" stop-color="#0d0d11"/></linearGradient>
<radialGradient id="luz" cx="78%" cy="38%" r="55%">
<stop offset="0" stop-color="#cdbcff" stop-opacity=".16"/><stop offset=".5" stop-color="#7d9cff" stop-opacity=".05"/>
<stop offset="1" stop-color="#08080b" stop-opacity="0"/></radialGradient>
<radialGradient id="luz2" cx="10%" cy="0%" r="45%">
<stop offset="0" stop-color="#a6f4ff" stop-opacity=".07"/><stop offset="1" stop-color="#08080b" stop-opacity="0"/></radialGradient>
<linearGradient id="borda" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#ffffff" stop-opacity=".16"/><stop offset=".5" stop-color="#ffffff" stop-opacity=".04"/>
<stop offset="1" stop-color="#ffffff" stop-opacity=".10"/></linearGradient>
<linearGradient id="some" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="#08080b"/><stop offset=".06" stop-color="#08080b" stop-opacity="0"/>
<stop offset=".94" stop-color="#08080b" stop-opacity="0"/><stop offset="1" stop-color="#08080b"/></linearGradient>
<pattern id="grade" width="40" height="40" patternUnits="userSpaceOnUse">
<path d="M40 0H0V40" fill="none" stroke="#ffffff" stroke-opacity=".035"/></pattern>
<clipPath id="cartao"><rect width="1280" height="520" rx="28"/></clipPath>
</defs>
<g clip-path="url(#cartao)">
<rect width="1280" height="520" fill="#08080b"/>
<rect width="1280" height="520" fill="url(#grade)"/>
<rect width="1280" height="520" fill="url(#luz)"/>
<rect width="1280" height="520" fill="url(#luz2)"/>

<g transform="translate(870.0 45.3) scale(11.667)" opacity="1"><path d="M7 4H17L21 9.5L12 20.5L3 9.5Z" fill="url(#corpo)"/><g fill="none" stroke="url(#prisma)" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" vector-effect="non-scaling-stroke"><path d="M7 4H17L21 9.5L12 20.5L3 9.5Z" vector-effect="non-scaling-stroke"/><path d="M3 9.5H21M7 4L9.5 9.5L12 4L14.5 9.5L17 4M9.5 9.5L12 20.5L14.5 9.5" vector-effect="non-scaling-stroke"/></g></g>
<g transform="translate(1157.3 109.8) scale(2.556)" opacity="0.85"><path d="M7 4H17L21 9.5L12 20.5L3 9.5Z" fill="url(#corpo)"/><g fill="none" stroke="url(#prisma)" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" vector-effect="non-scaling-stroke"><path d="M7 4H17L21 9.5L12 20.5L3 9.5Z" vector-effect="non-scaling-stroke"/><path d="M3 9.5H21M7 4L9.5 9.5L12 4L14.5 9.5L17 4M9.5 9.5L12 20.5L14.5 9.5" vector-effect="non-scaling-stroke"/></g></g>
<g transform="translate(795.0 293.3) scale(1.667)" opacity="0.7"><path d="M7 4H17L21 9.5L12 20.5L3 9.5Z" fill="url(#corpo)"/><g fill="none" stroke="url(#prisma)" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" vector-effect="non-scaling-stroke"><path d="M7 4H17L21 9.5L12 20.5L3 9.5Z" vector-effect="non-scaling-stroke"/><path d="M3 9.5H21M7 4L9.5 9.5L12 4L14.5 9.5L17 4M9.5 9.5L12 20.5L14.5 9.5" vector-effect="non-scaling-stroke"/></g></g>
<g transform="translate(1109.7 316.2) scale(3.444)" opacity="0.9"><path d="M7 4H17L21 9.5L12 20.5L3 9.5Z" fill="url(#corpo)"/><g fill="none" stroke="url(#prisma)" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" vector-effect="non-scaling-stroke"><path d="M7 4H17L21 9.5L12 20.5L3 9.5Z" vector-effect="non-scaling-stroke"/><path d="M3 9.5H21M7 4L9.5 9.5L12 4L14.5 9.5L17 4M9.5 9.5L12 20.5L14.5 9.5" vector-effect="non-scaling-stroke"/></g></g>
<g transform="translate(1006.3 395.1) scale(1.222)" opacity="0.55"><path d="M7 4H17L21 9.5L12 20.5L3 9.5Z" fill="url(#corpo)"/><g fill="none" stroke="url(#prisma)" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" vector-effect="non-scaling-stroke"><path d="M7 4H17L21 9.5L12 20.5L3 9.5Z" vector-effect="non-scaling-stroke"/><path d="M3 9.5H21M7 4L9.5 9.5L12 4L14.5 9.5L17 4M9.5 9.5L12 20.5L14.5 9.5" vector-effect="non-scaling-stroke"/></g></g>
<g transform="translate(732.0 116.0) scale(1.000)" opacity="0.5"><path d="M7 4H17L21 9.5L12 20.5L3 9.5Z" fill="url(#corpo)"/><g fill="none" stroke="url(#prisma)" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" vector-effect="non-scaling-stroke"><path d="M7 4H17L21 9.5L12 20.5L3 9.5Z" vector-effect="non-scaling-stroke"/><path d="M3 9.5H21M7 4L9.5 9.5L12 4L14.5 9.5L17 4M9.5 9.5L12 20.5L14.5 9.5" vector-effect="non-scaling-stroke"/></g></g>

<rect x="72" y="76" width="266" height="32" rx="7" fill="#e7e7ed"/>
<text x="205" y="97" class="mono" font-size="13" font-weight="500" fill="#131317" text-anchor="middle">ALUGUEL POR TEMPORADA</text>
<text x="64" y="262" class="marca" font-size="150" fill="#f1f1f5" letter-spacing="-3.75">Gemóvel</text>
<text x="74" y="318" class="texto" font-size="25" fill="#a7a7af">Imóveis, reservas, hóspedes e a equipe de limpeza</text>
<text x="74" y="352" class="texto" font-size="25" fill="#a7a7af">num só lugar, sem reserva em conflito.</text>

<line x1="0" y1="440" x2="1280" y2="440" stroke="#ffffff" stroke-opacity=".08"/>
<text x="-20" y="485" class="mono" font-size="14" fill="#63636c">ENTRADA <tspan fill="#a7a7af">15:00</tspan> · SAÍDA <tspan fill="#a7a7af">11:00</tspan> · LIMPEZA ENTRE ESTADIAS · RESERVAS SEM CONFLITO · ENTRADA <tspan fill="#a7a7af">15:00</tspan> · SAÍDA <tspan fill="#a7a7af">11:00</tspan> · LIMPEZA ENTRE ESTADIAS</text>
<rect y="441" width="1280" height="79" fill="url(#some)"/>
</g>
<rect x=".5" y=".5" width="1279" height="519" rx="27.5" fill="none" stroke="url(#borda)"/>
</svg>
"""

IDENTIDADE = r"""<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="300" viewBox="0 0 1280 300" role="img" aria-label="Identidade Lapidado: tema Obsidiana, tema Quartzo, prisma e cores de status">
<defs><style>@@FONTES@@
.marca{font-family:'Newsreader','Iowan Old Style','Palatino Linotype',Palatino,Georgia,serif;font-weight:500;font-optical-sizing:auto}
.texto{font-family:'Geist',system-ui,sans-serif}
.mono{font-family:'GeistMono',ui-monospace,monospace;letter-spacing:.16em}</style>
<linearGradient id="prisma" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#a6f4ff"/><stop offset=".35" stop-color="#cdbcff"/>
<stop offset=".7" stop-color="#ffb8e3"/><stop offset="1" stop-color="#ffe2a6"/></linearGradient>
<linearGradient id="prisma-h" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="#a6f4ff"/><stop offset=".35" stop-color="#cdbcff"/>
<stop offset=".7" stop-color="#ffb8e3"/><stop offset="1" stop-color="#ffe2a6"/></linearGradient>
<linearGradient id="corpo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2833"/><stop offset="1" stop-color="#0d0d11"/></linearGradient>
<linearGradient id="borda" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".16"/><stop offset="1" stop-color="#fff" stop-opacity=".05"/></linearGradient>
<clipPath id="esq"><rect width="640" height="300" rx="24"/></clipPath>
<clipPath id="tudo"><rect width="1280" height="300" rx="24"/></clipPath>
</defs>
<g clip-path="url(#tudo)">
<rect width="640" height="300" fill="#08080b"/>
<rect x="640" width="640" height="300" fill="#f1f1f5"/>
<rect x="0" y="0" width="1280" height="4" fill="url(#prisma-h)"/>

<text x="48" y="66" class="mono" font-size="12" fill="#898992">ADMINISTRAÇÃO · COMPUTADOR</text>
<text x="46" y="128" class="marca" font-size="58" letter-spacing="-1.16" fill="#f1f1f5">Obsidiana</text>
<text x="48" y="160" class="texto" font-size="17" fill="#a7a7af">Preto quase neutro, vidro só no que flutua.</text>
<rect x="48" y="206" width="112" height="34" rx="17" fill="#0f2a22"/><g transform="translate(59.3 211.4) scale(0.889)" fill="none" stroke="#2ee6a6" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"><path d="M7 4H17L21 9.5L12 20.5L3 9.5Z"/><path d="M3 9.5H21M7 4L9.5 9.5L12 4L14.5 9.5L17 4M9.5 9.5L12 20.5L14.5 9.5"/></g><text x="88" y="228" class="texto" font-size="15" font-weight="500" fill="#2ee6a6">Pronto</text>
<rect x="172" y="206" width="132" height="34" rx="17" fill="#2c2210"/><g transform="translate(183.3 211.4) scale(0.889)" fill="none" stroke="#ffb547" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"><path d="M7 4H17L21 9.5L12 20.5L3 9.5Z"/><path d="M3 9.5H21M7 4L9.5 9.5L12 4L14.5 9.5L17 4M9.5 9.5L12 20.5L14.5 9.5"/></g><text x="212" y="228" class="texto" font-size="15" font-weight="500" fill="#ffb547">Limpando</text>
<rect x="316" y="206" width="130" height="34" rx="17" fill="#2e1219"/><g transform="translate(327.3 211.4) scale(0.889)" fill="none" stroke="#ff4d6d" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"><path d="M7 4H17L21 9.5L12 20.5L3 9.5Z"/><path d="M3 9.5H21M7 4L9.5 9.5L12 4L14.5 9.5L17 4M9.5 9.5L12 20.5L14.5 9.5"/></g><text x="356" y="228" class="texto" font-size="15" font-weight="500" fill="#ff4d6d">Atrasada</text>
<rect x="458" y="206" width="110" height="34" rx="17" fill="#171c33"/><g transform="translate(469.3 211.4) scale(0.889)" fill="none" stroke="#7d9cff" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"><path d="M7 4H17L21 9.5L12 20.5L3 9.5Z"/><path d="M3 9.5H21M7 4L9.5 9.5L12 4L14.5 9.5L17 4M9.5 9.5L12 20.5L14.5 9.5"/></g><text x="498" y="228" class="texto" font-size="15" font-weight="500" fill="#7d9cff">Futura</text>

<text x="688" y="66" class="mono" font-size="12" fill="#63636c">EQUIPE · CELULAR</text>
<text x="686" y="128" class="marca" font-size="58" letter-spacing="-1.16" fill="#131317">Quartzo</text>
<text x="688" y="160" class="texto" font-size="17" fill="#4d4d56">Claro, botões grandes, feito para usar na rua.</text>
<rect x="688" y="206" width="112" height="34" rx="17" fill="#ffffff"/><g transform="translate(699.3 211.4) scale(0.889)" fill="none" stroke="#08936a" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"><path d="M7 4H17L21 9.5L12 20.5L3 9.5Z"/><path d="M3 9.5H21M7 4L9.5 9.5L12 4L14.5 9.5L17 4M9.5 9.5L12 20.5L14.5 9.5"/></g><text x="728" y="228" class="texto" font-size="15" font-weight="500" fill="#131317">Pronto</text>
<rect x="812" y="206" width="132" height="34" rx="17" fill="#ffffff"/><g transform="translate(823.3 211.4) scale(0.889)" fill="none" stroke="#a86400" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"><path d="M7 4H17L21 9.5L12 20.5L3 9.5Z"/><path d="M3 9.5H21M7 4L9.5 9.5L12 4L14.5 9.5L17 4M9.5 9.5L12 20.5L14.5 9.5"/></g><text x="852" y="228" class="texto" font-size="15" font-weight="500" fill="#131317">Limpando</text>
<rect x="956" y="206" width="130" height="34" rx="17" fill="#ffffff"/><g transform="translate(967.3 211.4) scale(0.889)" fill="none" stroke="#a8133a" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"><path d="M7 4H17L21 9.5L12 20.5L3 9.5Z"/><path d="M3 9.5H21M7 4L9.5 9.5L12 4L14.5 9.5L17 4M9.5 9.5L12 20.5L14.5 9.5"/></g><text x="996" y="228" class="texto" font-size="15" font-weight="500" fill="#131317">Atrasada</text>
<rect x="1098" y="206" width="110" height="34" rx="17" fill="#ffffff"/><g transform="translate(1109.3 211.4) scale(0.889)" fill="none" stroke="#3e5cb8" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"><path d="M7 4H17L21 9.5L12 20.5L3 9.5Z"/><path d="M3 9.5H21M7 4L9.5 9.5L12 4L14.5 9.5L17 4M9.5 9.5L12 20.5L14.5 9.5"/></g><text x="1138" y="228" class="texto" font-size="15" font-weight="500" fill="#131317">Futura</text>
</g>
<rect x=".5" y=".5" width="1279" height="299" rx="23.5" fill="none" stroke="#000" stroke-opacity=".08"/>
</svg>
"""

DIVISOR = r"""<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="8" viewBox="0 0 1280 8" aria-hidden="true">
<defs><linearGradient id="prisma" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#a6f4ff"/><stop offset=".35" stop-color="#cdbcff"/>
<stop offset=".7" stop-color="#ffb8e3"/><stop offset="1" stop-color="#ffe2a6"/></linearGradient>
<linearGradient id="prisma-h" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="#a6f4ff"/><stop offset=".35" stop-color="#cdbcff"/>
<stop offset=".7" stop-color="#ffb8e3"/><stop offset="1" stop-color="#ffe2a6"/></linearGradient><linearGradient id="fade" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".2" stop-color="#fff"/><stop offset=".8" stop-color="#fff"/>
<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="m"><rect width="1280" height="8" fill="url(#fade)"/></mask></defs>
<rect y="3" width="1280" height="2" rx="1" fill="url(#prisma-h)" mask="url(#m)"/></svg>
"""


def gerar():
    embutir = fontes()
    for nome, molde in (("banner.svg", BANNER), ("identidade.svg", IDENTIDADE), ("divisor.svg", DIVISOR)):
        (SAIDA / nome).write_text(molde.replace("@@FONTES@@", embutir), encoding="utf-8", newline="\n")
        print(f"docs/readme/{nome}")


if __name__ == "__main__":
    gerar()
