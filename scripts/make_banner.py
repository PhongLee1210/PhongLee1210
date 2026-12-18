import json
import sys
from html import escape

glyphs_path, output_path = sys.argv[1], sys.argv[2]
frozen_at = sys.argv[3] if len(sys.argv) > 3 else None
glyphs = json.load(open(glyphs_path))

ORANGE = "#FF9000"
WIDTH, HEIGHT = 1200, 360
FONT_SIZE = 150
SCALE = FONT_SIZE / glyphs["unitsPerEm"]
BASELINE_Y = 200
BOX_PADDING_X = 30
WORD_GAP = 22
CAP_TOP = 0.78 * FONT_SIZE
BOX_TOP_PADDING = 26
BOX_BOTTOM_PADDING = 34
LOGO_ENTRY_SECONDS = 2.8
PHRASE_CYCLE_SECONDS = 12
CHAR_WIDTH = 13.2
PHRASES = [
    "Full-Stack Software Engineer",
    "Shipping AI agents that convert",
    "Next.js / NestJS / FastAPI / AWS",
]

phong = glyphs["words"]["Phong"]
hub = glyphs["words"]["hub"]
phong_width = phong["advance"] * SCALE
hub_width = hub["advance"] * SCALE
box_width = hub_width + 2 * BOX_PADDING_X
total_width = phong_width + WORD_GAP + box_width
phong_x = (WIDTH - total_width) / 2
box_x = phong_x + phong_width + WORD_GAP
box_y = BASELINE_Y - CAP_TOP - BOX_TOP_PADDING
box_height = CAP_TOP + BOX_TOP_PADDING + BOX_BOTTOM_PADDING
hub_x = box_x + BOX_PADDING_X


def letters_markup(word, origin_x, css_class, first_delay, stagger, fill):
    parts = []
    for index, letter in enumerate(word["letters"]):
        x = origin_x + letter["x"] * SCALE
        delay = first_delay + index * stagger
        parts.append(
            f'<g class="{css_class}" style="animation-delay:{delay:.2f}s">'
            f'<path transform="translate({x:.2f},{BASELINE_Y}) scale({SCALE:.5f},{-SCALE:.5f})" d="{letter["d"]}" fill="{fill}"/></g>'
        )
    return "\n".join(parts)


def phrase_markup(index, phrase):
    text_width = len(phrase) * CHAR_WIDTH
    start_x = (WIDTH - text_width) / 2
    delay = LOGO_ENTRY_SECONDS + index * PHRASE_CYCLE_SECONDS / len(PHRASES)
    style = f'style="animation-delay:{delay:.2f}s"'
    return f'''<clipPath id="phraseClip{index}"><rect class="typer" {style} x="{start_x:.1f}" y="262" width="{text_width:.1f}" height="40"/></clipPath>
<g class="phrase" {style}>
  <g clip-path="url(#phraseClip{index})"><text class="tagline" x="{start_x:.1f}" y="290" textLength="{text_width:.1f}" lengthAdjust="spacingAndGlyphs">{escape(phrase)}</text></g>
  <g class="caret" {style}><rect class="cursor" x="{start_x - 14:.1f}" y="271" width="11" height="24" fill="{ORANGE}"/></g>
  <text class="prompt" x="{start_x - 34:.1f}" y="290">&gt;</text>
</g>'''


phrase_share = 100 / len(PHRASES)
type_end = phrase_share * 0.35
hold_end = phrase_share * 0.85
erase_end = phrase_share * 0.95
max_text_width = max(len(p) for p in PHRASES) * CHAR_WIDTH

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-label="PhongHub — Le Thanh Phong, Full-Stack Software Engineer">
<title>PhongHub — Le Thanh Phong</title>
<defs>
  <pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse">
    <circle cx="2" cy="2" r="1.2" fill="{ORANGE}" fill-opacity="0.10"/>
  </pattern>
  <radialGradient id="halo" cx="0.5" cy="0.5" r="0.5">
    <stop offset="0" stop-color="{ORANGE}" stop-opacity="0.28"/>
    <stop offset="1" stop-color="{ORANGE}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="shine" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#fff" stop-opacity="0"/>
    <stop offset="0.5" stop-color="#fff" stop-opacity="0.45"/>
    <stop offset="1" stop-color="#fff" stop-opacity="0"/>
  </linearGradient>
  <clipPath id="boxClip"><rect x="{box_x:.1f}" y="{box_y:.1f}" width="{box_width:.1f}" height="{box_height:.1f}" rx="14"/></clipPath>
</defs>
<style>
  .rise {{ opacity: 0; animation: rise .55s cubic-bezier(.2,.9,.3,1.3) forwards; }}
  @keyframes rise {{ from {{ opacity: 0; transform: translateY(46px); }} to {{ opacity: 1; transform: none; }} }}
  .box {{ transform-box: fill-box; transform-origin: left center; transform: scaleX(0);
          animation: open .6s cubic-bezier(.2,.9,.3,1.2) 1.1s forwards, pulse 3s ease-in-out 3s infinite; }}
  @keyframes open {{ to {{ transform: scaleX(1); }} }}
  @keyframes pulse {{ 0%, 100% {{ filter: drop-shadow(0 0 0 {ORANGE}); }} 50% {{ filter: drop-shadow(0 0 18px {ORANGE}); }} }}
  .pop {{ opacity: 0; transform-box: fill-box; transform-origin: center bottom; animation: pop .45s cubic-bezier(.2,.9,.3,1.6) forwards; }}
  @keyframes pop {{ from {{ opacity: 0; transform: scale(.3); }} to {{ opacity: 1; transform: none; }} }}
  .sweep {{ transform: translateX(-260px); animation: sweep 4s ease-in-out 2.6s infinite; }}
  @keyframes sweep {{ 0% {{ transform: translateX(-260px); }} 35%, 100% {{ transform: translateX({box_width + 260:.0f}px); }} }}
  .halo {{ animation: breathe 6s ease-in-out infinite alternate; transform-box: fill-box; transform-origin: center; }}
  @keyframes breathe {{ to {{ transform: scale(1.15); opacity: .7; }} }}
  .phrase {{ opacity: 0; animation: show {PHRASE_CYCLE_SECONDS}s step-end infinite; }}
  @keyframes show {{ 0% {{ opacity: 1; }} {phrase_share:.2f}% {{ opacity: 0; }} }}
  .typer {{ transform-box: fill-box; transform-origin: left; transform: scaleX(0); animation: type {PHRASE_CYCLE_SECONDS}s linear infinite; }}
  @keyframes type {{
    0% {{ transform: scaleX(0); animation-timing-function: steps(32, end); }}
    {type_end:.2f}% {{ transform: scaleX(1); }}
    {hold_end:.2f}% {{ transform: scaleX(1); animation-timing-function: steps(32, end); }}
    {erase_end:.2f}%, 100% {{ transform: scaleX(0); }}
  }}
  .caret {{ animation: caret {PHRASE_CYCLE_SECONDS}s linear infinite; }}
  @keyframes caret {{
    0% {{ transform: translateX(0); animation-timing-function: steps(32, end); }}
    {type_end:.2f}% {{ transform: translateX(var(--w)); }}
    {hold_end:.2f}% {{ transform: translateX(var(--w)); animation-timing-function: steps(32, end); }}
    {erase_end:.2f}%, 100% {{ transform: translateX(0); }}
  }}
  .cursor {{ animation: blink 1s step-end infinite; }}
  @keyframes blink {{ 50% {{ opacity: 0; }} }}
  .tagline {{ font: 600 22px ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; fill: #ffffff; }}
  .prompt {{ font: 700 22px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: {ORANGE}; }}
  .meta {{ font: 500 14px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: #8a8a8a; letter-spacing: 2px; }}
  @media (prefers-reduced-motion: reduce) {{
    *, *::before {{ animation: none !important; }}
    .rise, .pop {{ opacity: 1; transform: none; }}
    .box {{ transform: none; }}
    .phrase {{ opacity: 0; }}
    .phrase:first-of-type, .phrase0 {{ opacity: 1; }}
    .typer {{ transform: none; }}
  }}
</style>
<rect width="{WIDTH}" height="{HEIGHT}" rx="16" fill="#000"/>
<rect width="{WIDTH}" height="{HEIGHT}" rx="16" fill="url(#dots)"/>
<ellipse class="halo" cx="{box_x + box_width / 2:.1f}" cy="{box_y + box_height / 2:.1f}" rx="{box_width:.0f}" ry="{box_height:.0f}" fill="url(#halo)"/>
{letters_markup(phong, phong_x, "rise", 0.1, 0.12, "#ffffff")}
<rect class="box" x="{box_x:.1f}" y="{box_y:.1f}" width="{box_width:.1f}" height="{box_height:.1f}" rx="14" fill="{ORANGE}"/>
{letters_markup(hub, hub_x, "pop", 1.6, 0.14, "#000000")}
<g clip-path="url(#boxClip)"><rect class="sweep" x="{box_x - 200:.1f}" y="{box_y:.1f}" width="200" height="{box_height:.1f}" fill="url(#shine)"/></g>
{"".join(phrase_markup(i, p) for i, p in enumerate(PHRASES))}
<text class="meta" x="{WIDTH / 2}" y="336" text-anchor="middle">NHA TRANG, VN  ·  5+ YEARS  ·  PHONGHUB.CLOUD</text>
</svg>
'''

for index, phrase in enumerate(PHRASES):
    svg = svg.replace(
        f'<g class="caret" style="animation-delay:{LOGO_ENTRY_SECONDS + index * PHRASE_CYCLE_SECONDS / len(PHRASES):.2f}s">',
        f'<g class="caret" style="animation-delay:{LOGO_ENTRY_SECONDS + index * PHRASE_CYCLE_SECONDS / len(PHRASES):.2f}s;--w:{len(phrase) * CHAR_WIDTH + 14:.1f}px">',
    )
svg = svg.replace('<g class="phrase" style', '<g class="phrase phrase0" style', 1)

if frozen_at:
    svg = svg.replace("</style>", f"* {{ animation-play-state: paused !important; animation-delay: calc(-{frozen_at}s) !important; }}</style>")
open(output_path, "w").write(svg)
print(output_path, len(svg), "bytes")
