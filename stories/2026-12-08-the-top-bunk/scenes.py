"""Scenes for The Top Bunk (1920x1080 canvas, 864-wide strip shown around cx)."""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *

def pine(x, base, h, color):
    w = h * 0.36
    tiers = "".join(f'<polygon points="{x},{base - h + i*h*0.2:.0f} {x - w*(0.45+i*0.18):.0f},{base - h*0.55 + i*h*0.18:.0f} {x + w*(0.45+i*0.18):.0f},{base - h*0.55 + i*h*0.18:.0f}"/>' for i in range(3))
    return f'<g fill="{color}">{tiers}<rect x="{x-8}" y="{base - h*0.2:.0f}" width="16" height="{h*0.2:.0f}"/></g>'

def cabin_walls(defs_id="wall"):
    planks = "".join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="#120d0a" stroke-width="4"/>' for y in range(40, 820, 62))
    return f'''<rect width="{W}" height="{H}" fill="url(#{defs_id})"/>{planks}
<rect x="0" y="820" width="{W}" height="260" fill="#140e0b"/>
{''.join(f'<line x1="{x}" y1="820" x2="{x*1.3-290:.0f}" y2="1080" stroke="#0a0706" stroke-width="3"/>' for x in range(0, 2000, 140))}'''

WALL_DEFS = '''<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a1310"/><stop offset="1" stop-color="#2a1d16"/></linearGradient>'''

def window(x, y, w, h, moonlit=True):
    out = f'<rect x="{x-14}" y="{y-14}" width="{w+28}" height="{h+28}" fill="#0b0806"/>'
    out += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#winsky)"/>'
    out += pine(x + w*0.25, y + h, h*0.55, "#05070c") + pine(x + w*0.75, y + h, h*0.7, "#05070c")
    if moonlit:
        out += f'<circle cx="{x + w*0.6}" cy="{y + h*0.28}" r="{w*0.09:.0f}" fill="#e9e6d6"/>'
    out += f'<line x1="{x + w/2}" y1="{y}" x2="{x + w/2}" y2="{y+h}" stroke="#0b0806" stroke-width="9"/>'
    out += f'<line x1="{x}" y1="{y + h/2}" x2="{x+w}" y2="{y + h/2}" stroke="#0b0806" stroke-width="9"/>'
    return out

WIN_DEFS = '''<linearGradient id="winsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c2a4a"/><stop offset="1" stop-color="#4a5a7a"/></linearGradient>'''

def bunk(x, top_y, w=330, color="#0d0907", top_blanket=None, bottom_blanket=None, ladder=True, sag=0):
    """Bunk bed: posts at x and x+w, top mattress at top_y, bottom at top_y+300."""
    by = top_y + 300
    out = f'<g fill="{color}">'
    out += f'<rect x="{x-14}" y="{top_y-90}" width="22" height="{1080-(top_y-90)-180}"/><rect x="{x+w-8}" y="{top_y-90}" width="22" height="{1080-(top_y-90)-180}"/>'
    out += f'<rect x="{x-14}" y="{top_y+30}" width="{w+36}" height="20"/><rect x="{x-14}" y="{by+30}" width="{w+36}" height="20"/>'
    out += f'<rect x="{x-14}" y="{top_y-60}" width="{w+36}" height="12"/></g>'
    # mattresses
    out += f'<path d="M{x+8} {top_y+30} L{x+8} {top_y} Q{x+w/2} {top_y-6+sag} {x+w-8} {top_y} L{x+w-8} {top_y+30} Z" fill="#3a3530"/>'
    out += f'<rect x="{x+8}" y="{by}" width="{w-16}" height="30" fill="#3a3530"/>'
    if top_blanket: out += top_blanket
    if bottom_blanket: out += bottom_blanket
    if ladder:
        lx = x + w + 18
        out += f'<g stroke="{color}" stroke-width="12" stroke-linecap="round"><line x1="{lx}" y1="{top_y-40}" x2="{lx}" y2="{900}"/><line x1="{lx+60}" y1="{top_y-40}" x2="{lx+60}" y2="{900}"/>'
        out += "".join(f'<line x1="{lx}" y1="{yy}" x2="{lx+60}" y2="{yy}"/>' for yy in range(top_y, 900, 80)) + '</g>'
    return out

def sleeper(x, y, w=240, color="#2b4a6b"):
    """A small kid-shaped lump under a blanket, head on pillow."""
    return (f'<ellipse cx="{x+30}" cy="{y-8}" rx="40" ry="16" fill="#cfc7b8" opacity="0.8"/>'
            f'<circle cx="{x+40}" cy="{y-22}" r="22" fill="#1a1412"/>'
            f'<path d="M{x+60} {y} C{x+90} {y-40} {x+w-40} {y-34} {x+w} {y} Z" fill="{color}"/>')

scenes = {}

# S1 — summer camp at night, Cabin 9
cabins = ""
for (x, base, s, lit) in [(560, 760, 0.7, False), (1340, 770, 0.75, False)]:
    cabins += f'<g fill="#07080e"><rect x="{x-120*s:.0f}" y="{base-150*s:.0f}" width="{240*s:.0f}" height="{150*s:.0f}"/><polygon points="{x-150*s:.0f},{base-150*s:.0f} {x},{base-260*s:.0f} {x+150*s:.0f},{base-150*s:.0f}"/></g>'
main = f'''<g fill="#08080f">
<rect x="760" y="560" width="400" height="230"/>
<polygon points="720,565 960,400 1200,565"/>
<rect x="700" y="780" width="520" height="22"/>
<rect x="880" y="660" width="70" height="130" fill="#050508"/>
</g>
{lit_window(1010, 620, 90, 80, "#ffb54a")}
<rect x="900" y="500" width="120" height="44" rx="4" fill="#3b2a1c"/>
<text x="960" y="532" text-anchor="middle" font-family="{SERIF}" font-size="28" fill="#d9c49a" letter-spacing="2">CABIN 9</text>'''
trees = "".join(pine(x, b, h, c) for x, b, h, c in [
    (300, 800, 520, "#06080d"), (440, 780, 380, "#090b12"), (1500, 790, 460, "#06080d"), (1650, 800, 560, "#06080d"),
    (640, 700, 260, "#0c0f18"), (1270, 700, 280, "#0c0f18"), (1120, 560, 200, "#0e1220"), (820, 560, 180, "#0e1220")])
scenes["s1"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#sk1)"/>{stars(170, 520)}{moon(1180, 210, 70)}
<path d="M0 760 C400 730 1500 740 1920 760 L1920 1080 L0 1080Z" fill="#10121e"/>
{trees}{cabins}{main}
<ellipse cx="960" cy="930" rx="70" ry="16" fill="#1c0e08"/>
{glow(960, 900, 90, "#ff7a2a", 0.45)}
<g fill="#ff9a3a"><path d="M935 928 Q945 880 960 860 Q975 885 985 928Z"/></g><path d="M948 928 Q955 900 962 888 Q970 905 973 928Z" fill="#ffd27a"/>
<g stroke="#1a100a" stroke-width="12" stroke-linecap="round"><line x1="910" y1="938" x2="1010" y2="922"/><line x1="910" y1="922" x2="1010" y2="938"/></g>
{fog(820, op=0.12)}{grass(1080, 260, "#07080d", (16, 40))}
''', sky("sk1", "#04060e", "#141a33", "#2a2a46"))

# S2 — inside: bunks, the empty top bunk by the window
emptytop = f'<rect x="1000" y="388" width="300" height="10" fill="#57514a"/>'
scenes["s2"] = svg(f'''
{cabin_walls()}
{window(1040, 150, 220, 200)}
<polygon points="1040,350 1260,350 1320,700 980,700" fill="#9fb4e8" opacity="0.07"/>
{bunk(560, 520, 300, bottom_blanket=sleeper(580, 820, 260, "#2b4a6b"), top_blanket=sleeper(580, 520, 260, "#5a2b2b"), ladder=False)}
{bunk(990, 400, 320, bottom_blanket=sleeper(1010, 700, 270, "#2f5a3a"), ladder=True)}
<rect x="1000" y="388" width="300" height="12" fill="#6a645c" opacity="0.6"/>
{glow(1150, 380, 120, "#9fb4e8", 0.18)}
''', WALL_DEFS + WIN_DEFS)

# S3 — counselor in a bottom bunk, flashlight, kids asleep
scenes["s3"] = svg(f'''
{cabin_walls()}
{window(1340, 170, 170, 160)}
{bunk(560, 400, 340, top_blanket=sleeper(580, 400, 280, "#3a2b5a"), bottom_blanket=sleeper(580, 700, 280, "#2b4a6b"), ladder=False)}
{bunk(1000, 400, 340, top_blanket=sleeper(1020, 400, 280, "#5a4a2b"), ladder=False)}
<g>
<ellipse cx="1060" cy="690" rx="44" ry="17" fill="#cfc7b8" opacity="0.8"/>
<circle cx="1075" cy="668" r="28" fill="#1a1412"/>
<path d="M1100 700 C1140 640 1260 645 1320 700 Z" fill="#6b5a3a"/>
<rect x="1110" y="650" width="60" height="22" rx="8" fill="#2b2b30" transform="rotate(-12 1140 660)"/>
<polygon points="1168,646 1340,560 1360,640" fill="#ffe6a8" opacity="0.25"/>
{glow(1170, 650, 40, "#ffe6a8", 0.6)}
</g>
<text x="1120" y="560" font-family="{SANS}" font-size="20" fill="#000" opacity="0"> </text>
''', WALL_DEFS + WIN_DEFS)

# S4 — the ladder by the window, creaking
rungs = "".join(f'<rect x="860" y="{y}" width="220" height="26" rx="6" fill="url(#wood)"/>' for y in range(120, 1080, 190))
scenes["s4"] = svg(f'''
{cabin_walls()}
{window(1150, 140, 260, 260)}
<polygon points="1150,400 1410,400 1500,1080 1000,1080" fill="#9fb4e8" opacity="0.07"/>
<rect x="830" y="0" width="34" height="1080" fill="url(#wood)"/><rect x="1076" y="0" width="34" height="1080" fill="url(#wood)"/>
{rungs}
<g fill="#000" opacity="0.7" filter="url(#blur8)"><ellipse cx="980" cy="500" rx="80" ry="22"/></g>
<path d="M915 500 C915 470 960 455 1010 460 C1040 463 1050 480 1046 500 Z" fill="#cfd3dc" opacity="0.85"/>
<g stroke="#cfd3dc" stroke-width="10" stroke-linecap="round" opacity="0.85"><line x1="925" y1="495" x2="918" y2="508"/><line x1="945" y1="495" x2="941" y2="508"/><line x1="965" y1="497" x2="963" y2="510"/><line x1="985" y1="498" x2="985" y2="511"/></g>
<path d="M1000 460 C1010 380 1000 300 990 200 L1040 200 C1048 300 1046 390 1046 470Z" fill="#b8bcc6" opacity="0.8"/>
{glow(980, 480, 120, "#9fb4e8", 0.12)}
''', WALL_DEFS + WIN_DEFS + '''<linearGradient id="wood" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3a2a1e"/><stop offset="1" stop-color="#1a120c"/></linearGradient>''')

# S5 — top bunk sinks: shape under the blanket, against the moonlit window
shape = f'''<path d="M1020 420 C1050 300 1140 270 1200 300 C1250 320 1300 360 1320 420 Z" fill="#0a0a10"/>
<circle cx="1050" cy="372" r="34" fill="#0a0a10"/>
{eyes(1052, 368, gap=24, r=5, color="#ff3b2f")}'''
scenes["s5"] = svg(f'''
{cabin_walls()}
{window(960, 120, 400, 280)}
<polygon points="960,400 1360,400 1460,800 880,800" fill="#9fb4e8" opacity="0.08"/>
{bunk(990, 430, 360, ladder=True, sag=22, top_blanket=shape, bottom_blanket=sleeper(1010, 730, 300, "#2f5a3a"))}
{bunk(470, 430, 320, ladder=False, top_blanket=sleeper(490, 430, 260, "#5a2b2b"), bottom_blanket=sleeper(490, 730, 260, "#2b4a6b"))}
{glow(1160, 300, 160, "#9fb4e8", 0.15)}
''', WALL_DEFS + WIN_DEFS)

# S6 — breakfast: the old director sets down his coffee, dawn light
scenes["s6"] = svg(f'''
<rect width="{W}" height="{H}" fill="#1a1a22"/>
<rect x="560" y="80" width="800" height="430" fill="#0c0c12"/>
<rect x="590" y="110" width="350" height="370" fill="url(#dawn)"/><rect x="980" y="110" width="350" height="370" fill="url(#dawn)"/>
{pine(700, 480, 260, "#2a2a36")}{pine(850, 480, 200, "#2f2f3c")}{pine(1150, 480, 300, "#2a2a36")}{pine(1280, 480, 180, "#2f2f3c")}
<rect x="0" y="700" width="{W}" height="380" fill="#0f0d10"/>
<rect x="300" y="690" width="1320" height="40" fill="#3a2a1e"/>
<g fill="#060508">
<ellipse cx="960" cy="330" rx="80" ry="95"/>
<path d="M800 700 C800 520 860 450 960 440 C1060 450 1120 520 1120 700 Z"/>
<path d="M880 260 C900 220 1020 220 1040 260 L1060 275 L860 275Z"/>
<rect x="830" y="250" width="260" height="22" rx="10"/>
<path d="M1080 560 C1120 600 1130 650 1110 690 L1060 690 C1080 650 1070 610 1040 580Z"/>
</g>
<rect x="1100" y="640" width="60" height="58" rx="6" fill="#c9c2b0"/><path d="M1160 652 C1185 652 1185 685 1160 685" fill="none" stroke="#c9c2b0" stroke-width="8"/>
<g stroke="#c9c2b0" stroke-width="4" fill="none" opacity="0.5"><path d="M1118 630 C1108 610 1128 600 1118 580"/><path d="M1140 630 C1130 610 1150 600 1140 580"/></g>
{glow(960, 300, 300, "#e8b48a", 0.12)}
''', '''<linearGradient id="dawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a5878"/><stop offset="0.7" stop-color="#b88a7a"/><stop offset="1" stop-color="#e8b48a"/></linearGradient>''')

# S7 — last night: long pale limbs coming down the ladder, red light
limb = f'''<g stroke="#c7ccd6" fill="none" stroke-linecap="round" opacity="0.9">
<path d="M1330 405 C1350 470 1360 560 1372 640" stroke-width="20"/>
<path d="M1372 640 L1405 648" stroke-width="16"/>
<path d="M1395 640 C1420 642 1432 652 1430 664" stroke-width="7"/><path d="M1390 646 C1415 650 1425 660 1422 672" stroke-width="7"/>
<path d="M1290 410 C1320 500 1330 600 1320 720" stroke-width="26"/>
<path d="M1320 720 C1345 728 1380 730 1420 728" stroke-width="18"/>
</g>
<ellipse cx="1310" cy="392" rx="46" ry="40" fill="#0a0a10"/>
'''
scenes["s7"] = svg(f'''
{cabin_walls()}
<rect width="{W}" height="{H}" fill="#3a0505" opacity="0.35"/>
{window(1060, 110, 280, 220, moonlit=False)}
{bunk(980, 410, 380, ladder=True, sag=10, bottom_blanket=sleeper(1000, 710, 320, "#2f5a3a"))}
<path d="M990 410 C1060 300 1250 300 1340 410 Z" fill="#050407"/>
{limb}
{eyes(1310, 388, gap=26, r=6)}
{glow(1300, 560, 260, "#c2362b", 0.2)}
''', WALL_DEFS + WIN_DEFS)

for name, s in scenes.items():
    save(name, s)
print("drew", ", ".join(scenes))
