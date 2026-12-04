"""Scenes for The Big Tank."""
import sys, math; sys.path.insert(0, "../../toolkit")
from scenekit import *

DEFS = (sky("water", "#0d4a6e", "#07304d", "#03121f")
        + sky("waterR", "#3a0f14", "#220a10", "#0a0306")
        + sky("waterD", "#061722", "#030c14", "#010407")
        + sky("storm", "#020306", "#0a0e1a", "#1a2030")
        + '<linearGradient id="ray" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfefff" stop-opacity="0.35"/><stop offset="1" stop-color="#bfefff" stop-opacity="0"/></linearGradient>'
        + '<linearGradient id="torch" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff2c8" stop-opacity="0.5"/><stop offset="1" stop-color="#fff2c8" stop-opacity="0"/></linearGradient>'
        + '<radialGradient id="spot" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#e8f4ff" stop-opacity="0.35"/><stop offset="1" stop-color="#e8f4ff" stop-opacity="0"/></radialGradient>'
        + '<filter id="blur4"><feGaussianBlur stdDeviation="4"/></filter><filter id="blur14"><feGaussianBlur stdDeviation="14"/></filter>'
        + '<clipPath id="tank"><rect x="200" y="140" width="1520" height="740"/></clipPath>')


def shark(x, y, s=1.0, flip=False, color="#04121c", op=1.0):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s*f} {s})" fill="{color}" opacity="{op}">'
            '<path d="M-170 0 C-110 -34 20 -40 120 -14 C150 -8 170 -2 180 4 C150 14 110 22 40 26 C-40 30 -120 20 -170 0Z"/>'
            '<path d="M-10 -32 L30 -96 L52 -28Z"/>'
            '<path d="M-160 0 L-230 -60 L-210 2 L-236 52Z"/>'
            '<path d="M30 20 L-10 64 L70 22Z"/>'
            '<path d="M-90 -18 L-80 -40 L-66 -20Z"/></g>')


def bubbles(n, x0, x1, y0, y1, op=0.5):
    return "".join(f'<circle cx="{rnd.randint(x0, x1)}" cy="{rnd.randint(y0, y1)}" r="{rnd.choice([3, 4, 6, 8])}" fill="none" stroke="#cdeeff" stroke-width="2" opacity="{rnd.uniform(0.15, op):.2f}"/>' for _ in range(n))


def rocks(y, color="#020a10"):
    return (f'<path d="M200 {y} C300 {y-80} 380 {y-60} 450 {y-120} C520 {y-160} 600 {y-40} 700 {y-70} C820 {y-100} 900 {y-20} 1000 {y-50} '
            f'C1120 {y-90} 1200 {y-30} 1320 {y-110} C1400 {y-170} 1500 {y-60} 1600 {y-90} C1660 {y-110} 1700 {y-40} 1720 {y-30} L1720 880 L200 880Z" fill="{color}"/>'
            + "".join(f'<path d="M{x} {y-40} q{rnd.randint(-30,30)} -80 {rnd.randint(-20,20)} -{rnd.randint(110,200)}" stroke="{color}" stroke-width="10" fill="none" stroke-linecap="round"/>' for x in (340, 560, 880, 1240, 1480, 1630)))


def frame():
    return ('<rect x="0" y="0" width="1920" height="140" fill="#05070b"/><rect x="0" y="880" width="1920" height="200" fill="#05070b"/>'
            '<rect x="0" y="0" width="200" height="1080" fill="#05070b"/><rect x="1720" y="0" width="200" height="1080" fill="#05070b"/>'
            '<rect x="190" y="130" width="1540" height="760" fill="none" stroke="#1b2430" stroke-width="20"/>'
            '<rect x="0" y="960" width="1920" height="120" fill="#0b0f15"/><line x1="0" y1="960" x2="1920" y2="960" stroke="#1d2633" stroke-width="4"/>')


def guard(cx, base, h=330, color="#010205"):
    return figure(cx, base, h, color).replace('</g>', '', 0) + f'<rect x="{cx - h*.09:.0f}" y="{base - h*.99:.0f}" width="{h*.18:.0f}" height="{h*.035:.0f}" fill="{color}"/>'


def sign_note(x, y, w, h, lines, rot=-3):
    t = "".join(f'<text x="{x + w/2}" y="{y + 70 + i*58}" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="44" fill="#2b2620">{s}</text>' for i, s in enumerate(lines))
    return (f'<g transform="rotate({rot} {x + w/2} {y + h/2})"><rect x="{x+8}" y="{y+10}" width="{w}" height="{h}" fill="#000" opacity="0.4" filter="url(#blur8)"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#e6dcc0"/>'
            f'<rect x="{x + w/2 - 50}" y="{y - 16}" width="100" height="34" fill="#d8d0b8" opacity="0.75"/>{t}</g>')


# S1 — the fish food bin with the taped rule, blue tank glow behind
save("s1", svg(f'''
<rect width="{W}" height="{H}" fill="#03080d"/>
<rect x="0" y="0" width="{W}" height="700" fill="url(#water)" opacity="0.55"/>
{shark(1500, 300, 0.9, True, "#03111a", 0.7)}{shark(420, 420, 0.6, False, "#03111a", 0.5)}
{bubbles(40, 0, 1920, 50, 650, 0.35)}
<rect x="0" y="700" width="{W}" height="380" fill="#070b10"/>
<rect x="0" y="690" width="{W}" height="16" fill="#1a2430"/>
<path d="M640 470 L1280 470 L1250 1000 L670 1000Z" fill="#1c3a2c"/>
<path d="M640 470 L1280 470 L1250 1000 L670 1000Z" fill="#000" opacity="0.35"/>
<rect x="610" y="430" width="700" height="60" rx="10" fill="#244a38"/>
<rect x="890" y="445" width="140" height="22" rx="10" fill="#10241b"/>
<path d="M680 500 L700 990 M1240 500 L1220 990" stroke="#132a20" stroke-width="10"/>
{sign_note(740, 560, 440, 250, ["Never stand alone", "at the big tank", "in the dark."], rot=-2)}
{glow(960, 250, 420, "#59c8ff", 0.12)}
{fog(700, "#7fd0ff", 0.08)}
''', DEFS))

# S2 — the big tank lit blue, sharks, tiny guard in front
rays = "".join(f'<polygon points="{x},140 {x+60},140 {x+200},880 {x+60},880" fill="url(#ray)"/>' for x in range(260, 1700, 230))
save("s2", svg(f'''
<rect width="{W}" height="{H}" fill="#02050a"/>
<g clip-path="url(#tank)"><rect x="200" y="140" width="1520" height="740" fill="url(#water)"/>{rays}
{shark(1250, 380, 1.4, True, "#062033")}{shark(620, 560, 1.0, False, "#06202f")}{shark(1450, 640, 0.7, True, "#082638", 0.8)}
{bubbles(70, 200, 1720, 150, 860)}{rocks(880, "#031018")}</g>
{frame()}
<ellipse cx="960" cy="970" rx="900" ry="80" fill="#3ab4ff" opacity="0.12" filter="url(#blur30)"/>
{guard(960, 1000, 330)}
''', DEFS))

# S3 — aquarium building in a storm
bolt = '<path d="M1380 0 L1330 180 L1380 190 L1300 400 L1420 160 L1370 150 L1420 0Z" fill="#e8f0ff"/>'
save("s3", svg(f'''
<rect width="{W}" height="{H}" fill="url(#storm)"/>
{bolt}{glow(1360, 200, 260, "#cfe0ff", 0.25)}
<g fill="#05070c">
<path d="M520 820 L520 540 C600 380 1320 380 1400 540 L1400 820Z"/>
<rect x="420" y="620" width="1080" height="200"/>
<rect x="900" y="360" width="16" height="120"/>
</g>
<path d="M520 540 C600 380 1320 380 1400 540" stroke="#9fb4d8" stroke-width="5" fill="none" opacity="0.4"/>
<rect x="880" y="700" width="160" height="120" fill="#0d3c5a"/><rect x="880" y="700" width="160" height="120" fill="#3ab4ff" opacity="0.3" filter="url(#blur30)"/>
<line x1="960" y1="700" x2="960" y2="820" stroke="#05070c" stroke-width="6"/>
{"".join(f'<rect x="{x}" y="650" width="70" height="40" fill="#0b2a40"/>' for x in (500, 620, 1230, 1350))}
<rect x="760" y="560" width="400" height="44" fill="#0a0d14"/>
<text x="960" y="592" text-anchor="middle" font-family="{SANS}" font-size="30" letter-spacing="8" fill="#5f7a96">AQUARIUM</text>
<path d="M0 820 L1920 820 L1920 1080 L0 1080Z" fill="#080b12"/>
<path d="M0 900 L1920 900" stroke="#1a2438" stroke-width="3" opacity="0.6"/>
<g opacity="0.3">{"".join(f'<line x1="{x}" y1="0" x2="{x-180}" y2="{H}" stroke="#dfe6ff" stroke-width="2"/>' for x in range(0, 2200, 55))}</g>
{fog(820, "#9fb4d8", 0.14)}
''', DEFS))

# S4 — power out: red emergency light, black tank, guard with flashlight
save("s4", svg(f'''
<rect width="{W}" height="{H}" fill="#050102"/>
<g clip-path="url(#tank)"><rect x="200" y="140" width="1520" height="740" fill="url(#waterR)"/>{rocks(880, "#080102")}
{shark(1300, 420, 1.2, True, "#120406", 0.5)}</g>
{frame()}
<rect width="{W}" height="{H}" fill="#ff1a1a" opacity="0.06"/>
<rect x="900" y="60" width="120" height="40" rx="8" fill="#ff3020"/>{glow(960, 80, 140, "#ff2a1a", 0.7)}
<polygon points="1000,690 1400,500 1400,800" fill="url(#torch)"/>
<ellipse cx="1330" cy="640" rx="120" ry="160" fill="url(#spot)"/>
{guard(940, 1000, 340)}
<rect x="980" y="680" width="40" height="18" rx="6" fill="#0a0a0a"/>
''', DEFS))

# S5 — close-up of dark glass in the flashlight circle, something faint behind
save("s5", svg(f'''
<rect width="{W}" height="{H}" fill="url(#waterD)"/>
<circle cx="960" cy="520" r="360" fill="#2a6a8c" opacity="0.35"/>
<circle cx="960" cy="520" r="380" fill="#59c8ff" opacity="0.12" filter="url(#blur30)"/>
{bubbles(30, 640, 1280, 220, 820, 0.5)}
<g opacity="0.35" fill="#c9d8e6">
<ellipse cx="1060" cy="640" rx="70" ry="90" filter="url(#blur14)"/>
<path d="M990 720 C1000 820 1120 820 1130 720Z" filter="url(#blur14)"/></g>
{"".join(f'<circle cx="960" cy="520" r="{r}" fill="none" stroke="#cfeaff" stroke-width="3" opacity="{0.25 - i*0.06:.2f}"/>' for i, r in enumerate((40, 80, 130, 190)))}
<line x1="300" y1="100" x2="700" y2="980" stroke="#ffffff" stroke-width="6" opacity="0.05"/>
<line x1="1400" y1="80" x2="1700" y2="900" stroke="#ffffff" stroke-width="10" opacity="0.04"/>
<rect x="0" y="0" width="{W}" height="{H}" fill="#ff1a1a" opacity="0.04"/>
''', DEFS))

# S6 — lights back: sharks crammed in the far corner
crowd = "".join(shark(1300 + dx, 260 + dy, s, True, c) for dx, dy, s, c in ((0, 0, 0.8, "#05202f"), (60, 120, 0.9, "#06263a"), (-40, 230, 0.75, "#05202f"), (80, 330, 0.85, "#072a40"), (10, 450, 0.7, "#06263a")))
save("s6", svg(f'''
<rect width="{W}" height="{H}" fill="#02050a"/>
<g clip-path="url(#tank)"><rect x="200" y="140" width="1520" height="740" fill="url(#water)"/>{rays}
{crowd}{bubbles(60, 200, 1720, 150, 860)}{rocks(880, "#031018")}
<ellipse cx="760" cy="520" rx="420" ry="300" fill="#7fd8ff" opacity="0.10" filter="url(#blur60)"/></g>
{frame()}
{guard(760, 1000, 330)}
''', DEFS))

# S7 — small pale handprint on the inside of the glass
def hand(cx, cy, s=1.0, op=0.85):
    fingers = "".join(f'<ellipse cx="{cx + dx*s:.0f}" cy="{cy + dy*s:.0f}" rx="{13*s:.0f}" ry="{l*s:.0f}" transform="rotate({a} {cx + dx*s:.0f} {cy + dy*s:.0f})"/>' for dx, dy, l, a in ((-58, -40, 34, -35), (-28, -92, 44, -10), (2, -104, 48, 0), (32, -96, 44, 10), (58, -72, 36, 22)))
    return (f'<g fill="#d8e6ea" opacity="{op}"><ellipse cx="{cx}" cy="{cy}" rx="{52*s:.0f}" ry="{58*s:.0f}"/>{fingers}</g>'
            f'<g fill="#d8e6ea" opacity="0.4" filter="url(#blur14)"><ellipse cx="{cx}" cy="{cy - 30*s:.0f}" rx="{90*s:.0f}" ry="{110*s:.0f}"/></g>')
save("s7", svg(f'''
<rect width="{W}" height="{H}" fill="url(#water)"/>
{"".join(f'<polygon points="{x},0 {x+80},0 {x+260},1080 {x+80},1080" fill="url(#ray)"/>' for x in range(0, 1920, 300))}
{shark(1600, 260, 0.6, True, "#05202f", 0.6)}
{bubbles(50, 0, 1920, 0, 1080)}
{hand(960, 600, 2.0)}
<g fill="#d8e6ea" opacity="0.35">{"".join(f'<circle cx="{960 + rnd.randint(-90, 90)}" cy="{700 + rnd.randint(0, 120)}" r="{rnd.choice([3, 4, 5])}"/>' for _ in range(14))}</g>
<line x1="300" y1="0" x2="600" y2="1080" stroke="#ffffff" stroke-width="10" opacity="0.05"/>
''', DEFS))

# S8 — looking up at the open feeding hatch, pale fingers curled over the rim
fing = "".join(f'<path d="M{x} 600 C{x-6} 640 {x-4} 690 {x+2} 720 C{x+8} 740 {x+30} 740 {x+32} 718 C{x+34} 690 {x+30} 640 {x+28} 600Z" fill="#d8e6ea"/>' for x in (830, 880, 932, 984))
save("s8", svg(f'''
<rect width="{W}" height="{H}" fill="#020406"/>
{"".join(f'<rect x="{x}" y="0" width="14" height="1080" fill="#0b1118"/>' for x in range(100, 1920, 260))}
<rect x="0" y="180" width="{W}" height="14" fill="#0b1118"/>
<path d="M560 600 L1360 600 L1460 1080 L460 1080Z" fill="#0f1720"/>
<path d="M640 600 L1280 600 L1340 1080 L580 1080Z" fill="url(#water)"/>
{glow(960, 800, 300, "#59c8ff", 0.35)}
{"".join(f'<path d="M{x} {y} q30 -10 60 0 t60 0" stroke="#bfefff" stroke-width="3" fill="none" opacity="0.3"/>' for x, y in ((700, 700), (900, 780), (760, 880), (1000, 960), (820, 1020)))}
<path d="M640 600 L1280 600 L1220 220 L700 220Z" fill="#1b2633"/>
<path d="M640 600 L700 220 M1280 600 L1220 220" stroke="#2c3d50" stroke-width="8"/>
<rect x="900" y="380" width="120" height="26" rx="8" fill="#0b1118"/>
<rect x="620" y="590" width="680" height="22" fill="#2c3d50"/>
<g opacity="0.95">{fing}</g>
<g fill="#d8e6ea" opacity="0.35" filter="url(#blur8)"><rect x="820" y="600" width="210" height="130" rx="40"/></g>
<g fill="#9fdcff" opacity="0.7">{"".join(f'<ellipse cx="{x}" cy="{y}" rx="6" ry="12"/>' for x, y in ((850, 760), (905, 800), (955, 770), (1000, 830)))}</g>
<rect x="0" y="0" width="{W}" height="{H}" fill="#000" opacity="0.15"/>
''', DEFS))
