import sys
from html import escape

output_path, theme = sys.argv[1], sys.argv[2]
THEMES = {
    "dark": dict(card="#0f1426", border="#2a2f45", title="#e6edf3", body="#9aa4b2", accent="#ff4fb3", track="#2a2f45"),
    "light": dict(card="#ffffff", border="#e2dcef", title="#1f2328", body="#57606a", accent="#d6247f", track="#e2dcef"),
}
colors = THEMES[theme]
ROLES = [
    ("2023 — Now", "Software Engineer", "HiliosAI",
     ["AI sales agents: +60–90% qualified leads",
      "GraphQL + REST APIs with contract tests",
      "Docker CI/CD (GitHub Actions), SSR/SSG perf"]),
    ("2022 — 2025", "Full-stack Web Developer", "LTV",
     ["Vue.js + Node.js apps on AWS",
      "Legacy modules split into microservices",
      "Automated testing and CI/CD pipelines"]),
    ("2021 — 2022", "IT Support Technician", "FPT Telecom",
     ["Corporate IT support and customer service"]),
]
WIDTH, CARD_WIDTH, CARD_GAP, TOP = 1200, 370, 25, 40
HEIGHT = 250
FONT = '-apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif'
STAGGER_SECONDS = 0.6

cards = []
for index, (period, position, company, highlights) in enumerate(ROLES):
    x = 20 + index * (CARD_WIDTH + CARD_GAP)
    bullet_lines = "".join(
        f'<text class="body" x="{x + 24}" y="{TOP + 118 + line * 24}">› {escape(text)}</text>'
        for line, text in enumerate(highlights)
    )
    cards.append(f'''
<g class="card" style="animation-delay:{0.4 + index * STAGGER_SECONDS:.1f}s">
  <circle cx="{x + 24}" cy="{TOP - 14}" r="7" fill="{colors['accent']}"/>
  <rect x="{x}" y="{TOP}" width="{CARD_WIDTH}" height="{HEIGHT - TOP - 20}" rx="12" fill="{colors['card']}" stroke="{colors['border']}"/>
  <text class="period" x="{x + 24}" y="{TOP + 34}">{period}</text>
  <text class="title" x="{x + 24}" y="{TOP + 62}">{escape(position)}</text>
  <text class="company" x="{x + 24}" y="{TOP + 86}">@ {escape(company)}</text>
  {bullet_lines}
</g>''')

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-label="Experience: HiliosAI, LTV, FPT Telecom">
<title>Experience timeline</title>
<style>
  .track {{ stroke: {colors['track']}; stroke-width: 3; }}
  .progress {{ stroke: {colors['accent']}; stroke-width: 3; stroke-dasharray: 1; stroke-dashoffset: 1; animation: grow 2s ease-out forwards; }}
  @keyframes grow {{ to {{ stroke-dashoffset: 0; }} }}
  .card {{ opacity: 0; animation: rise .7s ease-out forwards; }}
  @keyframes rise {{ from {{ opacity: 0; transform: translateY(12px); }} to {{ opacity: 1; transform: none; }} }}
  .period {{ font: 600 13px ui-monospace, SFMono-Regular, Menlo, monospace; fill: {colors['accent']}; letter-spacing: 1px; }}
  .title {{ font: 700 19px {FONT}; fill: {colors['title']}; }}
  .company {{ font: 500 15px {FONT}; fill: {colors['body']}; }}
  .body {{ font: 400 13.5px {FONT}; fill: {colors['body']}; }}
  @media (prefers-reduced-motion: reduce) {{
    .card, .progress {{ animation: none; opacity: 1; stroke-dashoffset: 0; }}
  }}
</style>
<line class="track" x1="20" y1="{TOP - 14}" x2="{WIDTH - 20}" y2="{TOP - 14}"/>
<line class="progress" pathLength="1" x1="20" y1="{TOP - 14}" x2="{WIDTH - 20}" y2="{TOP - 14}"/>
{"".join(cards)}
</svg>
'''
open(output_path, "w").write(svg)
print(output_path, len(svg), "bytes")
