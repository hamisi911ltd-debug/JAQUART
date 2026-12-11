import os

OUT = os.path.join(os.path.dirname(__file__), "..", "src", "assets", "categories")
os.makedirs(OUT, exist_ok=True)

NAVY = "#0B1F4D"
NAVY2 = "#13306E"
RED = "#E31E24"
WHITE = "#FFFFFF"

def wrap(icon_paths):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
  <defs>
    <radialGradient id="bg" cx="35%" cy="30%" r="80%">
      <stop offset="0%" stop-color="{NAVY2}"/>
      <stop offset="100%" stop-color="{NAVY}"/>
    </radialGradient>
  </defs>
  <rect width="200" height="200" fill="url(#bg)"/>
  <circle cx="100" cy="100" r="94" fill="none" stroke="{RED}" stroke-width="5"/>
  {icon_paths}
</svg>'''

icons = {}

icons["engine"] = wrap(f'''
  <g fill="none" stroke="{WHITE}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
    <rect x="55" y="70" width="90" height="60" rx="6"/>
    <rect x="70" y="50" width="25" height="20" rx="3"/>
    <rect x="105" y="50" width="25" height="20" rx="3"/>
    <line x1="55" y1="95" x2="30" y2="95"/>
    <line x1="145" y1="95" x2="170" y2="95"/>
    <circle cx="75" cy="112" r="6" fill="{RED}" stroke="none"/>
    <circle cx="100" cy="112" r="6" fill="{RED}" stroke="none"/>
    <circle cx="125" cy="112" r="6" fill="{RED}" stroke="none"/>
  </g>''')

icons["suspension"] = wrap(f'''
  <g fill="none" stroke="{WHITE}" stroke-width="7" stroke-linecap="round">
    <path d="M100 40 L100 55"/>
    <path d="M78 55 Q100 65 122 55 Q100 45 78 68 Q100 78 122 68 Q100 58 78 81 Q100 91 122 81 Q100 71 78 94 Q100 104 122 94"/>
    <path d="M100 104 L100 150"/>
    <rect x="85" y="150" width="30" height="16" rx="3" fill="{RED}" stroke="none"/>
  </g>''')

icons["brakes"] = wrap(f'''
  <g>
    <circle cx="100" cy="100" r="42" fill="none" stroke="{WHITE}" stroke-width="7"/>
    <circle cx="100" cy="100" r="10" fill="{WHITE}"/>
    <g stroke="{WHITE}" stroke-width="5">
      <line x1="100" y1="64" x2="100" y2="74"/>
      <line x1="100" y1="126" x2="100" y2="136"/>
      <line x1="64" y1="100" x2="74" y2="100"/>
      <line x1="126" y1="100" x2="136" y2="100"/>
      <line x1="75" y1="75" x2="82" y2="82"/>
      <line x1="118" y1="118" x2="125" y2="125"/>
      <line x1="125" y1="75" x2="118" y2="82"/>
      <line x1="82" y1="118" x2="75" y2="125"/>
    </g>
    <rect x="128" y="86" width="26" height="28" rx="6" fill="{RED}"/>
  </g>''')

icons["filters"] = wrap(f'''
  <g>
    <rect x="78" y="55" width="44" height="70" rx="10" fill="none" stroke="{WHITE}" stroke-width="7"/>
    <line x1="78" y1="75" x2="122" y2="75" stroke="{WHITE}" stroke-width="5"/>
    <path d="M100 135 Q115 155 100 168 Q85 155 100 135 Z" fill="{RED}"/>
  </g>''')

icons["electrical"] = wrap(f'''
  <g>
    <rect x="55" y="80" width="90" height="55" rx="8" fill="none" stroke="{WHITE}" stroke-width="7"/>
    <rect x="75" y="68" width="14" height="14" fill="{WHITE}"/>
    <rect x="111" y="68" width="14" height="14" fill="{WHITE}"/>
    <path d="M108 90 L88 112 L100 112 L92 128 L116 103 L103 103 Z" fill="{RED}"/>
  </g>''')

icons["cooling"] = wrap(f'''
  <g fill="{WHITE}">
    <circle cx="100" cy="100" r="8"/>
    <g>
      <path d="M100 100 Q104 60 130 55 Q118 85 100 100Z"/>
      <path d="M100 100 Q140 104 145 130 Q115 118 100 100Z"/>
      <path d="M100 100 Q96 140 70 145 Q82 115 100 100Z"/>
      <path d="M100 100 Q60 96 55 70 Q85 82 100 100Z"/>
    </g>
    <circle cx="100" cy="100" r="46" fill="none" stroke="{RED}" stroke-width="5"/>
  </g>''')

icons["transmission"] = wrap(f'''
  <g fill="none" stroke="{WHITE}" stroke-width="7">
    <circle cx="78" cy="100" r="22"/>
    <circle cx="124" cy="100" r="30"/>
    <circle cx="78" cy="100" r="6" fill="{RED}" stroke="none"/>
    <circle cx="124" cy="100" r="8" fill="{RED}" stroke="none"/>
  </g>''')

icons["body"] = wrap(f'''
  <g fill="none" stroke="{WHITE}" stroke-width="7" stroke-linejoin="round">
    <path d="M45 120 L55 95 Q65 80 85 80 L120 80 Q138 80 148 98 L156 120 Z"/>
    <line x1="45" y1="120" x2="156" y2="120"/>
    <circle cx="70" cy="122" r="12" fill="{RED}" stroke="none"/>
    <circle cx="132" cy="122" r="12" fill="{RED}" stroke="none"/>
  </g>''')

icons["interior"] = wrap(f'''
  <g fill="none" stroke="{WHITE}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
    <path d="M70 60 L70 110 Q70 122 82 122 L128 122"/>
    <path d="M70 110 L135 110 Q148 110 148 123 L148 150"/>
    <line x1="128" y1="122" x2="128" y2="150"/>
  </g>
  <rect x="62" y="52" width="24" height="16" rx="4" fill="{RED}"/>''')

icons["wheels"] = wrap(f'''
  <g>
    <circle cx="100" cy="100" r="46" fill="none" stroke="{WHITE}" stroke-width="10"/>
    <circle cx="100" cy="100" r="26" fill="none" stroke="{WHITE}" stroke-width="5"/>
    <circle cx="100" cy="100" r="7" fill="{RED}"/>
    <g stroke="{WHITE}" stroke-width="5">
      <line x1="100" y1="74" x2="100" y2="88"/>
      <line x1="100" y1="112" x2="100" y2="126"/>
      <line x1="74" y1="100" x2="88" y2="100"/>
      <line x1="112" y1="100" x2="126" y2="100"/>
    </g>
  </g>''')

for name, svg in icons.items():
    path = os.path.join(OUT, f"{name}.svg")
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg)
    print("wrote", path)
