"""Scenes for The Floor Above."""
import sys, random
sys.path.insert(0, "../../toolkit")
from scenekit import *

R = random.Random(41)
scenes = {}

WALL = "#1a1a26"
WALL_D = "#11111a"
CEIL = "#14141e"


def boards(y0, y1, col="#16121a", line="#0b090e", step=70, op=0.9):
    """Wood floor planks seen in perspective (vanishing at 960)."""
    out = f'<rect x="0" y="{y0}" width="{W}" height="{y1 - y0}" fill="{col}"/>'
    for k in range(-14, 15):
        x0 = 960 + k * step * 0.6
        x1 = 960 + k * step * 2.4
        out += f'<line x1="{x0:.0f}" y1="{y0}" x2="{x1:.0f}" y2="{y1}" stroke="{line}" stroke-width="3" opacity="{op}"/>'
    return out


def bed(x, y, col="#0c0b12", sheet="#2a2c3e"):
    """Bed seen from the side; (x, y) is the top-left of the mattress."""
    return (f'<rect x="{x - 30}" y="{y - 150}" width="34" height="290" rx="6" fill="{col}"/>'
            f'<rect x="{x + 560}" y="{y - 60}" width="30" height="200" rx="6" fill="{col}"/>'
            f'<rect x="{x}" y="{y}" width="570" height="70" rx="10" fill="{sheet}"/>'
            f'<rect x="{x}" y="{y + 70}" width="570" height="40" fill="{col}"/>'
            f'<rect x="{x + 10}" y="{y - 26}" width="150" height="34" rx="16" fill="#3a3c52"/>')


def sleeper(x, y, sheet="#2a2c3e"):
    """Person lying in bed under a blanket, head on pillow, looking up."""
    return (f'<ellipse cx="{x + 90}" cy="{y - 22}" rx="34" ry="30" fill="#0a090f"/>'
            f'<path d="M{x + 120} {y - 10} C{x + 220} {y - 60} {x + 420} {y - 50} {x + 560} {y - 10} L{x + 570} {y + 40} L{x + 120} {y + 40} Z" fill="{sheet}"/>'
            f'<path d="M{x + 130} {y - 14} C{x + 230} {y - 62} {x + 420} {y - 52} {x + 560} {y - 12}" stroke="#41445c" stroke-width="5" fill="none"/>')


def person(cx, base, h=420, col="#060509", arms_up=False):
    s = h / 420
    def P(dx, dy): return f"{cx + dx * s:.0f} {base - dy * s:.0f}"
    arms = (f'<path d="M{P(-40, 330)} L{P(-70, 430)} L{P(-60, 520)}" stroke="{col}" stroke-width="{22 * s:.0f}" fill="none" stroke-linecap="round"/>'
            f'<path d="M{P(40, 330)} L{P(60, 430)} L{P(40, 520)}" stroke="{col}" stroke-width="{22 * s:.0f}" fill="none" stroke-linecap="round"/>') if arms_up else (
            f'<path d="M{P(-44, 330)} L{P(-62, 190)}" stroke="{col}" stroke-width="{22 * s:.0f}" stroke-linecap="round"/>'
            f'<path d="M{P(44, 330)} L{P(62, 190)}" stroke="{col}" stroke-width="{22 * s:.0f}" stroke-linecap="round"/>')
    return (f'<g fill="{col}"><ellipse cx="{cx}" cy="{base - 385 * s:.0f}" rx="{30 * s:.0f}" ry="{36 * s:.0f}"/>'
            f'<path d="M{P(-50, 345)} C{P(-58, 280)} {P(-48, 220)} {P(-40, 190)} L{P(-36, 0)} L{P(-6, 0)} L{P(0, 170)} L{P(6, 0)} L{P(36, 0)} L{P(40, 190)} C{P(48, 220)} {P(58, 280)} {P(50, 345)} C{P(30, 360)} {P(-30, 360)} {P(-50, 345)} Z"/>'
            f'{arms}</g>')


def vent(cx, cy, w=150, h=90, open_=False, col="#2a2a36"):
    if open_:
        return (f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" fill="#000"/>'
                f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" fill="none" stroke="#3a3a48" stroke-width="6"/>')
    slats = "".join(f'<line x1="{cx - w / 2 + 10}" y1="{cy - h / 2 + 12 + i * 14}" x2="{cx + w / 2 - 10}" y2="{cy - h / 2 + 12 + i * 14}" stroke="#0a0a10" stroke-width="6"/>' for i in range(int((h - 16) / 14)))
    return f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" fill="{col}"/>{slats}'


def dust(n, x0, x1, y0, y1, op=0.25):
    return "".join(f'<circle cx="{R.randint(x0, x1)}" cy="{R.randint(y0, y1)}" r="{R.choice([1.5, 2, 2.5, 3])}" fill="#d8d2c0" opacity="{R.uniform(0.08, op):.2f}"/>' for _ in range(n))


def window_moon(x, y, w, h, op=0.9):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#1c2640"/>'
            f'<circle cx="{x + w * .65}" cy="{y + h * .3}" r="{w * .12}" fill="#e6e2d2" opacity="{op}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#7a90c0" opacity="0.25" filter="url(#blur30)"/>'
            f'<line x1="{x + w / 2}" y1="{y}" x2="{x + w / 2}" y2="{y + h}" stroke="#08070d" stroke-width="8"/>'
            f'<line x1="{x}" y1="{y + h / 2}" x2="{x + w}" y2="{y + h / 2}" stroke="#08070d" stroke-width="8"/>'
            f'<rect x="{x - 10}" y="{y - 10}" width="{w + 20}" height="{h + 20}" fill="none" stroke="#08070d" stroke-width="14"/>')


def footprints_ceiling(xs, y, op=0.35):
    """Faint dark shoe shapes pressing through a ceiling (seen from below)."""
    out = ""
    for i, x in enumerate(xs):
        yy = y + (14 if i % 2 else -14)
        out += f'<ellipse cx="{x}" cy="{yy}" rx="26" ry="11" fill="#000" opacity="{op}" filter="url(#blur8)"/>'
    return out


# S1 — apartment building at night: my window lit, the one above dark
bsky = sky("sk1", "#06070f", "#101326", "#1d1a2c")
wins = ""
for row, y in enumerate([200, 380, 560, 740]):
    for col_, x in enumerate([700, 880, 1040, 1200]):
        if row == 2 and col_ == 1:
            wins += lit_window(x, y, 110, 130, "#ffb54a")
        elif row == 1 and col_ == 1:
            wins += f'<rect x="{x}" y="{y}" width="110" height="130" fill="#05050a"/><rect x="{x}" y="{y}" width="110" height="130" fill="none" stroke="#202030" stroke-width="6"/>'
        elif (row, col_) in [(0, 3), (3, 0)]:
            wins += lit_window(x, y, 110, 130, "#6f7fa8")
        else:
            wins += f'<rect x="{x}" y="{y}" width="110" height="130" fill="#0e1020"/><line x1="{x + 55}" y1="{y}" x2="{x + 55}" y2="{y + 130}" stroke="#08070d" stroke-width="5"/>'
scenes["s1"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#sk1)"/>
{stars(120, 500, 0.6)}
{moon(1500, 180, 60)}
<rect x="200" y="380" width="380" height="700" fill="#0a0a14"/>
<rect x="1380" y="300" width="420" height="780" fill="#0a0a14"/>
<rect x="640" y="120" width="720" height="960" fill="#151424"/>
<rect x="620" y="100" width="760" height="30" fill="#0c0b16"/>
{wins}
<rect x="900" y="920" width="200" height="160" fill="#2a1d12"/>
{glow(1000, 930, 80, "#ffb54a", 0.35)}
<rect x="980" y="860" width="40" height="22" fill="#ffcf7a"/>
<path d="M880 380 C900 330 990 330 990 380" fill="none" stroke="#ff3b2f" stroke-width="0" />
{fog(1000, "#8a90a8", 0.18, 120)}
''', bsky)

# S2 — bedroom at 2 a.m., lying awake, shadows of footsteps on the ceiling
scenes["s2"] = svg(f'''
<rect width="{W}" height="{H}" fill="{WALL}"/>
<rect x="0" y="0" width="{W}" height="260" fill="{CEIL}"/>
<line x1="0" y1="260" x2="{W}" y2="260" stroke="#0a0a12" stroke-width="10"/>
{footprints_ceiling([700, 820, 940, 1060, 1180], 150, 0.55)}
{window_moon(1290, 380, 230, 280)}
<polygon points="1290,660 1520,660 1700,1080 1180,1080" fill="#7a90c0" opacity="0.08"/>
{boards(900, 1080)}
<rect x="430" y="700" width="90" height="150" fill="#0d0c14"/>
<rect x="445" y="640" width="12" height="60" fill="#0d0c14"/><ellipse cx="451" cy="630" rx="40" ry="26" fill="#0d0c14"/>
<text x="475" y="752" text-anchor="middle" font-family="{MONO}" font-size="26" fill="#ff4a3a">2:04</text>
{glow(475, 744, 40, "#ff3b2f", 0.4)}
{bed(640, 780)}
{sleeper(640, 780)}
{fog(950, "#5a6080", 0.08, 90)}
''')

# S3 — standing on the bed, banging the ceiling with a broom
scenes["s3"] = svg(f'''
<rect width="{W}" height="{H}" fill="{WALL}"/>
<rect x="0" y="0" width="{W}" height="200" fill="{CEIL}"/>
<line x1="0" y1="200" x2="{W}" y2="200" stroke="#0a0a12" stroke-width="10"/>
{window_moon(1360, 330, 220, 270)}
{boards(900, 1080)}
{bed(600, 800)}
{person(930, 800, 440, arms_up=True)}
<line x1="890" y1="560" x2="1010" y2="215" stroke="#3a2a1a" stroke-width="12" stroke-linecap="round"/>
<path d="M985 230 L1060 200 L960 200 Z" fill="#5a4a2a"/>
<g stroke="#e8e2d0" stroke-width="4" opacity="0.7" fill="none" stroke-linecap="round">
<path d="M1060 230 L1110 250"/><path d="M1070 200 L1130 190"/><path d="M940 230 L890 250"/></g>
{dust(40, 900, 1120, 200, 420, 0.5)}
<path d="M1010 200 L1030 170 L1020 140 M1010 200 L980 165" stroke="#0a0a12" stroke-width="4" fill="none"/>
''')

# S4 — lying in bed, staring up; three cracks right above the face
scenes["s4"] = svg(f'''
<rect width="{W}" height="{H}" fill="{CEIL}"/>
<rect x="0" y="0" width="{W}" height="{H}" fill="#24243a" opacity="0.3"/>
{glow(960, 420, 330, "#3a1018", 0.5)}
<g stroke="#050508" stroke-width="6" fill="none" stroke-linecap="round">
<path d="M900 360 L870 320 L880 280 M900 360 L940 330 M900 360 L880 400"/>
<path d="M960 440 L1000 400 L990 360 M960 440 L930 480 M960 440 L1010 470"/>
<path d="M1030 360 L1060 320 M1030 360 L1070 390 L1100 380 M1030 360 L1010 320"/></g>
<circle cx="900" cy="360" r="16" fill="#050508"/><circle cx="960" cy="440" r="16" fill="#050508"/><circle cx="1030" cy="360" r="16" fill="#050508"/>
{dust(80, 820, 1110, 330, 800, 0.6)}
<ellipse cx="960" cy="1080" rx="300" ry="160" fill="#3a3c52"/>
<ellipse cx="960" cy="1010" rx="95" ry="115" fill="#0a090f"/>
<path d="M600 1080 C640 960 800 920 960 1000 C1120 920 1280 960 1320 1080 Z" fill="#2a2c3e"/>
<ellipse cx="930" cy="985" rx="10" ry="6" fill="#e8e2d0" opacity="0.8"/><ellipse cx="990" cy="985" rx="10" ry="6" fill="#e8e2d0" opacity="0.8"/>
''')

# S5 — on the couch with every light on, shadow shapes on the ceiling
lamp = lambda x, y: (f'<rect x="{x - 6}" y="{y}" width="12" height="{900 - y}" fill="#0c0b12"/>'
                     f'<polygon points="{x - 60},{y} {x + 60},{y} {x + 40},{y - 90} {x - 40},{y - 90}" fill="#f3c27a"/>'
                     + glow(x, y - 40, 160, "#ffb54a", 0.55))
scenes["s5"] = svg(f'''
<rect width="{W}" height="{H}" fill="#2a2430"/>
<rect x="0" y="0" width="{W}" height="220" fill="#1d1824"/>
<line x1="0" y1="220" x2="{W}" y2="220" stroke="#0a0a12" stroke-width="10"/>
{footprints_ceiling([760, 880], 120, 0.6)}
<ellipse cx="960" cy="110" rx="70" ry="22" fill="#000" opacity="0.5" filter="url(#blur8)"/>
<circle cx="960" cy="110" r="22" fill="#f8e0a8"/>{glow(960, 120, 120, "#ffcf7a", 0.5)}
{lamp(620, 560)}{lamp(1300, 560)}
{boards(880, 1080, "#1e1820", "#100c12")}
<rect x="700" y="640" width="520" height="80" rx="20" fill="#3a1d22"/>
<rect x="680" y="700" width="560" height="150" rx="24" fill="#4a242a"/>
<rect x="660" y="660" width="60" height="190" rx="20" fill="#3a1d22"/><rect x="1200" y="660" width="60" height="190" rx="20" fill="#3a1d22"/>
<g fill="#07060a"><ellipse cx="960" cy="560" rx="38" ry="44"/>
<path d="M900 720 C890 650 910 600 960 595 C1010 600 1030 650 1020 720 Z"/>
<path d="M890 720 L960 640 L1040 720 Z"/></g>
<ellipse cx="960" cy="555" rx="8" ry="5" fill="#e8e2d0" opacity="0.0"/>
''')

# S6 — hallway, super unlocking the door upstairs with a flashlight
scenes["s6"] = svg(f'''
<rect width="{W}" height="{H}" fill="#14131c"/>
<polygon points="0,0 {W},0 1200,300 720,300" fill="#0f0e16"/>
<polygon points="0,{H} {W},{H} 1200,760 720,760" fill="#1a1416"/>
<polygon points="0,0 720,300 720,760 0,{H}" fill="#1a1924"/>
<polygon points="{W},0 1200,300 1200,760 {W},{H}" fill="#17161f"/>
<rect x="720" y="300" width="480" height="460" fill="#08080c"/>
<polygon points="1340,240 1560,170 1560,960 1340,880" fill="#3a2418"/>
<polygon points="1350,255 1550,190 1550,945 1350,868" fill="none" stroke="#1a100a" stroke-width="6"/>
<text x="1450" y="330" text-anchor="middle" font-family="{SANS}" font-size="44" font-weight="700" fill="#c9b48a" transform="skewY(-12) translate(0,300)">5B</text>
<circle cx="1385" cy="580" r="10" fill="#c9b48a"/>
{person(1180, 980, 520, col="#050407")}
<path d="M1230 690 L1370 600" stroke="#050407" stroke-width="22" stroke-linecap="round"/>
<polygon points="1300,640 1560,500 1560,760" fill="#ffe7a8" opacity="0.12"/>
{glow(1390, 590, 70, "#ffd27a", 0.6)}
<circle cx="980" cy="270" r="10" fill="#c8c890" opacity="0.6"/>{glow(960, 280, 60, "#c8c890", 0.25)}
{fog(900, "#606478", 0.1, 100)}
''')

# S7 — empty dusty apartment from above; a clean body-shaped space in the dust
dfloor = boards(0, 1080, "#2a2620", "#1a1712", 90, 0.7)
scenes["s7"] = svg(f'''
{dfloor}
<rect width="{W}" height="{H}" fill="#9a9080" opacity="0.32"/>
{dust(700, 0, 1920, 0, 1080, 0.35)}
<polygon points="1250,0 1700,0 1500,1080 900,1080" fill="#b8c4e0" opacity="0.12"/>
<g fill="#2a2620" opacity="0.95">
<ellipse cx="960" cy="300" rx="58" ry="66"/>
<path d="M880 370 C870 360 1050 360 1040 370 L1060 560 C1060 600 1040 640 1030 660 L1020 900 L975 900 L962 690 L948 900 L900 900 L890 660 C880 640 860 600 860 560 Z"/>
<path d="M880 390 L820 600 L835 610 L895 410 Z"/><path d="M1040 390 L1100 600 L1085 610 L1025 410 Z"/>
</g>
<ellipse cx="960" cy="300" rx="22" ry="14" fill="#1a1712" opacity="0.8"/>
<rect x="1240" y="560" width="160" height="96" fill="#000"/>
<rect x="1240" y="560" width="160" height="96" fill="none" stroke="#4a443a" stroke-width="6"/>
''')

# S8 — close on the open vent, grate gone, handprints in dust leading in
scenes["s8"] = svg(f'''
{boards(0, 1080, "#2a2620", "#1a1712", 120, 0.6)}
<rect width="{W}" height="{H}" fill="#9a9080" opacity="0.28"/>
{dust(500, 0, 1920, 0, 1080, 0.35)}
<rect x="720" y="330" width="480" height="300" fill="#000"/>
<rect x="720" y="330" width="480" height="300" fill="none" stroke="#4a443a" stroke-width="14"/>
<polygon points="740,350 1180,350 1100,420 820,420" fill="#0a0a0a"/>
<g fill="#2a2620" opacity="0.95">
<g transform="rotate(-10 860 760)"><ellipse cx="860" cy="760" rx="26" ry="30"/><rect x="834" y="700" width="12" height="36" rx="6"/><rect x="847" y="690" width="12" height="46" rx="6"/><rect x="861" y="688" width="12" height="48" rx="6"/><rect x="874" y="696" width="12" height="40" rx="6"/><rect x="882" y="754" width="30" height="12" rx="6" transform="rotate(-30 882 760)"/></g>
<g transform="rotate(10 1060 820)"><ellipse cx="1060" cy="820" rx="26" ry="30"/><rect x="1034" y="760" width="12" height="36" rx="6"/><rect x="1047" y="750" width="12" height="46" rx="6"/><rect x="1061" y="748" width="12" height="48" rx="6"/><rect x="1074" y="756" width="12" height="40" rx="6"/><rect x="1082" y="814" width="30" height="12" rx="6" transform="rotate(-30 1082 820)"/></g>
<g transform="rotate(-8 900 960)"><ellipse cx="900" cy="960" rx="26" ry="30"/><rect x="874" y="900" width="12" height="36" rx="6"/><rect x="887" y="890" width="12" height="46" rx="6"/><rect x="901" y="888" width="12" height="48" rx="6"/><rect x="914" y="896" width="12" height="40" rx="6"/><rect x="922" y="954" width="30" height="12" rx="6" transform="rotate(-30 922 960)"/></g>
<g transform="rotate(12 1100 1010)"><ellipse cx="1100" cy="1010" rx="26" ry="30"/><rect x="1074" y="950" width="12" height="36" rx="6"/><rect x="1087" y="940" width="12" height="46" rx="6"/><rect x="1101" y="938" width="12" height="48" rx="6"/><rect x="1114" y="946" width="12" height="40" rx="6"/><rect x="1122" y="1004" width="30" height="12" rx="6" transform="rotate(-30 1122 1010)"/></g>
</g>
{glow(960, 480, 120, "#3a0a10", 0.5)}
''')

# S9 — my bedroom ceiling vent, grate hanging open; eyes in the dark
scenes["s9"] = svg(f'''
<rect width="{W}" height="{H}" fill="{WALL}"/>
<rect x="0" y="0" width="{W}" height="300" fill="{CEIL}"/>
<line x1="0" y1="300" x2="{W}" y2="300" stroke="#0a0a12" stroke-width="10"/>
<rect x="860" y="120" width="200" height="110" fill="#000"/>
<rect x="860" y="120" width="200" height="110" fill="none" stroke="#2e2e3c" stroke-width="8"/>
<g transform="rotate(62 860 230)">{vent(940, 275, 180, 100)}</g>
{eyes(960, 172, 40, 7)}
<path d="M900 230 c4 30 -6 60 4 90 M930 230 c2 40 -4 70 2 104 M990 230 c-2 36 4 70 -2 100" stroke="#08070c" stroke-width="12" fill="none" stroke-linecap="round"/>
{window_moon(1380, 420, 220, 260, 0.7)}
{boards(900, 1080)}
{bed(660, 780)}
{sleeper(660, 780)}
{fog(950, "#5a6080", 0.08, 90)}
''')

BIGF = ('<filter id="bb30" x="-150%" y="-150%" width="400%" height="400%"><feGaussianBlur stdDeviation="30"/></filter>'
        '<filter id="bb60" x="-150%" y="-150%" width="400%" height="400%"><feGaussianBlur stdDeviation="60"/></filter>'
        '<filter id="bb8" x="-150%" y="-150%" width="400%" height="400%"><feGaussianBlur stdDeviation="8"/></filter>')
for k, v in scenes.items():
    v = v.replace("<defs>", "<defs>" + BIGF, 1)
    for a in ("8", "30", "60"):
        v = v.replace(f'filter="url(#blur{a})"', f'filter="url(#bb{a})"')
    save(k, v)
