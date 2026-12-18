import re, sys

traced_path, output_path, theme = sys.argv[1], sys.argv[2], sys.argv[3]
traced = open(traced_path).read()
logo_paths = re.findall(r'd="([^"]+)"', traced)

THEMES = {
    "dark": dict(bg1="#070b1a", bg2="#140a2a", grid="#ffffff", grid_op="0.04",
                 text="#e6edf3", muted="#8b949e", stroke="#ff4fb3"),
    "light": dict(bg1="#fdf8ef", bg2="#f3ecff", grid="#000000", grid_op="0.05",
                  text="#1f2328", muted="#57606a", stroke="#d6247f"),
}
colors = THEMES[theme]

WIDTH, HEIGHT = 1200, 360
LOGO_SCALE = 0.42
logo_width = 2000 * LOGO_SCALE
logo_x = (WIDTH - logo_width) / 2
logo_y = 40
TAGLINE = "Full-Stack Software Engineer  ·  AI Agents  ·  Cloud-Native"
TAGLINE_WIDTH = 640
TAGLINE_CHARS = len(TAGLINE)
CYCLE = "12s"

path_elements = "\n".join(
    f'<path class="ink" pathLength="1" d="{d}"/>' for d in logo_paths
)

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-label="PhongHub — Le Thanh Phong, Full-Stack Software Engineer">
<title>PhongHub — Le Thanh Phong</title>
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{colors['bg1']}"/>
    <stop offset="1" stop-color="{colors['bg2']}"/>
  </linearGradient>
  <linearGradient id="ink" x1="0" y1="0" x2="1" y2="0" spreadMethod="reflect">
    <stop offset="0" stop-color="#ff4fb3"/>
    <stop offset="0.5" stop-color="#ff9a3c"/>
    <stop offset="1" stop-color="#22d3ee"/>
    <animateTransform attributeName="gradientTransform" type="translate" values="0 0;1 0" dur="6s" repeatCount="indefinite"/>
  </linearGradient>
  <linearGradient id="shine" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#fff" stop-opacity="0"/>
    <stop offset="0.5" stop-color="#fff" stop-opacity="0.55"/>
    <stop offset="1" stop-color="#fff" stop-opacity="0"/>
  </linearGradient>
  <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
    <path d="M32 0H0V32" fill="none" stroke="{colors['grid']}" stroke-opacity="{colors['grid_op']}"/>
  </pattern>
  <filter id="glow" x="-10%" y="-30%" width="120%" height="160%">
    <feGaussianBlur stdDeviation="6" result="blur"/>
    <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="40"/></filter>
  <clipPath id="logoClip">
    <g transform="translate({logo_x:.1f},{logo_y + 430 * LOGO_SCALE:.1f}) scale({LOGO_SCALE / 10},{-LOGO_SCALE / 10})">
      {"".join(f'<path d="{d}"/>' for d in logo_paths)}
    </g>
  </clipPath>
  <clipPath id="typeClip"><rect class="typer" x="{(WIDTH - TAGLINE_WIDTH) / 2}" y="270" width="{TAGLINE_WIDTH}" height="40"/></clipPath>
</defs>
<style>
  .ink {{ fill: url(#ink); fill-opacity: 0; stroke: {colors['stroke']}; stroke-width: 28;
          stroke-dasharray: 1 1.05; stroke-dashoffset: 1.02; animation: draw {CYCLE} ease-in-out infinite; }}
  @keyframes draw {{
    0%   {{ stroke-dashoffset: 1.02; fill-opacity: 0; stroke-opacity: 0; }}
    2%   {{ stroke-dashoffset: 0.98; fill-opacity: 0; stroke-opacity: 1; }}
    30%  {{ stroke-dashoffset: 0; fill-opacity: 0; stroke-opacity: 1; }}
    40%  {{ stroke-dashoffset: 0; fill-opacity: 1; stroke-opacity: 0; }}
    90%  {{ stroke-dashoffset: 0; fill-opacity: 1; stroke-opacity: 0; }}
    100% {{ stroke-dashoffset: 1.02; fill-opacity: 0; stroke-opacity: 0; }}
  }}
  .typer {{ transform-box: fill-box; transform-origin: left; animation: type {CYCLE} steps({TAGLINE_CHARS}, end) infinite; }}
  @keyframes type {{
    0%, 38% {{ transform: scaleX(0); }}
    60%, 90% {{ transform: scaleX(1); }}
    100% {{ transform: scaleX(0); }}
  }}
  .caret {{ animation: caret {CYCLE} steps({TAGLINE_CHARS}, end) infinite; }}
  @keyframes caret {{
    0%, 38% {{ transform: translateX(0); }}
    60%, 90% {{ transform: translateX({TAGLINE_WIDTH}px); }}
    100% {{ transform: translateX(0); }}
  }}
  .cursor {{ animation: blink 1s step-end infinite; }}
  @keyframes blink {{ 50% {{ opacity: 0; }} }}
  .sweep {{ animation: sweep {CYCLE} ease-in-out infinite; }}
  @keyframes sweep {{
    0%, 42% {{ transform: translateX(-400px); }}
    58%, 100% {{ transform: translateX({WIDTH + 400}px); }}
  }}
  .orb {{ animation: float 9s ease-in-out infinite alternate; }}
  .orb.b {{ animation-duration: 11s; animation-delay: -4s; }}
  @keyframes float {{ to {{ transform: translate(40px, -24px); }} }}
  .tagline {{ font: 600 22px ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; fill: {colors['text']}; }}
  .meta {{ font: 500 14px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: {colors['muted']}; letter-spacing: 2px; }}
  @media (prefers-reduced-motion: reduce) {{
    .ink, .typer, .caret, .cursor, .sweep, .orb {{ animation: none; }}
    .caret {{ transform: translateX({TAGLINE_WIDTH}px); }}
    .ink {{ fill-opacity: 1; stroke-opacity: 0; stroke-dashoffset: 0; }}
    .typer {{ transform: none; }}
  }}
</style>
<rect width="{WIDTH}" height="{HEIGHT}" rx="16" fill="url(#bg)"/>
<rect width="{WIDTH}" height="{HEIGHT}" rx="16" fill="url(#grid)"/>
<circle class="orb" cx="200" cy="110" r="90" fill="#ff4fb3" opacity="0.22" filter="url(#soft)"/>
<circle class="orb b" cx="1010" cy="240" r="100" fill="#22d3ee" opacity="0.20" filter="url(#soft)"/>
<g filter="url(#glow)" transform="translate({logo_x:.1f},{logo_y + 430 * LOGO_SCALE:.1f}) scale({LOGO_SCALE / 10},{-LOGO_SCALE / 10})">
{path_elements}
</g>
<g clip-path="url(#logoClip)"><rect class="sweep" x="0" y="0" width="220" height="{HEIGHT}" fill="url(#shine)"/></g>
<g clip-path="url(#typeClip)">
  <text class="tagline" x="{WIDTH / 2}" y="298" text-anchor="middle" textLength="{TAGLINE_WIDTH}" lengthAdjust="spacingAndGlyphs">{TAGLINE.replace("·", "&#183;")}</text>
</g>
<g class="caret"><rect class="cursor" x="{(WIDTH - TAGLINE_WIDTH) / 2 + 4}" y="279" width="11" height="24" fill="{colors['stroke']}"/></g>
<text class="meta" x="{WIDTH / 2}" y="338" text-anchor="middle">NHA TRANG, VN  ·  5+ YEARS  ·  PHONGHUB.CLOUD</text>
</svg>
'''
if len(sys.argv) > 4:
    frozen_at = sys.argv[4]
    svg = svg.replace("</style>", f"* {{ animation-play-state: paused !important; animation-delay: -{frozen_at}s !important; }}</style>")
open(output_path, "w").write(svg)
print(output_path, len(svg), "bytes")
