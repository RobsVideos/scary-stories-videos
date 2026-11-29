"""Scenes for The Second Goodnight (a childhood sleepover, a mother's one rule, and a goodnight said twice)."""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *

WARM = "#ffb54a"
HALL = "#ffc471"
RED = "#ff3b2f"

DEFS = sky("night", "#04050d", "#141a36", "#2c2440") + \
    '<filter id="bb30" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="30"/></filter>' + \
    '<filter id="bb60" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="60"/></filter>' + \
    '<filter id="bb12" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="12"/></filter>' + \
    '<filter id="bb4" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="4"/></filter>'


def g(cx, cy, r, color, op=0.6, f="bb30"):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}" opacity="{op}" filter="url(#{f})"/>'


def tree(x, base, s=1.0, col="#05060c"):
    return (f'<g fill="{col}" transform="translate({x} {base}) scale({s})">'
            f'<rect x="-14" y="-160" width="28" height="160"/>'
            f'<ellipse cx="0" cy="-260" rx="130" ry="150"/><ellipse cx="-70" cy="-200" rx="90" ry="90"/>'
            f'<ellipse cx="80" cy="-210" rx="95" ry="95"/><ellipse cx="10" cy="-360" rx="90" ry="90"/></g>')


def house_front(lit_upstairs=True, porch=True, kid=False, car=False, upstairs_col=WARM):
    """Two-storey suburban house, centred on x=960."""
    col = "#0a0b16"; roof = "#07080f"
    x, w, base, h = 640, 640, 860, 420
    o = [f'<rect x="{x}" y="{base - h}" width="{w}" height="{h}" fill="{col}"/>',
         f'<polygon points="{x - 40},{base - h} {x + w / 2},{base - h - 230} {x + w + 40},{base - h}" fill="{roof}"/>',
         f'<rect x="{x + w - 150}" y="{base - h - 200}" width="44" height="120" fill="{roof}"/>',
         # siding lines
         "".join(f'<line x1="{x}" y1="{y}" x2="{x + w}" y2="{y}" stroke="#0e1020" stroke-width="3"/>' for y in range(base - h + 20, base, 28))]
    # upstairs windows
    for i, wx in enumerate((x + 90, x + w - 200)):
        if lit_upstairs and i == 1:
            o.append(lit_window(wx, base - h + 60, 110, 130, upstairs_col, col))
            o.append(g(wx + 55, base - h + 125, 140, upstairs_col, 0.25, "bb60"))
        else:
            o.append(f'<rect x="{wx}" y="{base - h + 60}" width="110" height="130" fill="#141a2e"/>'
                     f'<line x1="{wx + 55}" y1="{base - h + 60}" x2="{wx + 55}" y2="{base - h + 190}" stroke="{col}" stroke-width="6"/>'
                     f'<line x1="{wx}" y1="{base - h + 125}" x2="{wx + 110}" y2="{base - h + 125}" stroke="{col}" stroke-width="6"/>')
    # small attic window
    o.append(f'<circle cx="{x + w / 2}" cy="{base - h - 90}" r="34" fill="#11162a"/>')
    # downstairs
    o.append(f'<rect x="{x + 70}" y="{base - 200}" width="150" height="120" fill="#121729"/>')
    o.append(f'<rect x="{x + w - 220}" y="{base - 200}" width="150" height="120" fill="#121729"/>')
    if porch:
        o.append(f'<rect x="{x + 230}" y="{base - 240}" width="180" height="16" fill="{roof}"/>')
        o.append(f'<polygon points="{x + 210},{base - 240} {x + 320},{base - 290} {x + 430},{base - 240}" fill="{roof}"/>')
        o.append(f'<rect x="{x + 240}" y="{base - 224}" width="12" height="224" fill="{roof}"/><rect x="{x + 388}" y="{base - 224}" width="12" height="224" fill="{roof}"/>')
        o.append(f'<rect x="{x + 282}" y="{base - 190}" width="76" height="190" fill="#05060b"/>')
        o.append(g(x + 420, base - 200, 70, WARM, 0.5) + f'<circle cx="{x + 420}" cy="{base - 200}" r="8" fill="#fff0c8"/>')
        o.append(f'<polygon points="{x + 240},{base} {x + 400},{base} {x + 470},{base + 120} {x + 170},{base + 120}" fill="{WARM}" opacity="0.10"/>')
    if kid:
        # small child with backpack and rolled sleeping bag walking up the path
        kx, kb = 960, 1010
        o.append(f'<g fill="#020205"><circle cx="{kx}" cy="{kb - 150}" r="24"/>'
                 f'<path d="M{kx - 26} {kb} L{kx - 22} {kb - 70} C{kx - 34} {kb - 105} {kx - 26} {kb - 125} {kx} {kb - 126} C{kx + 26} {kb - 125} {kx + 34} {kb - 105} {kx + 22} {kb - 70} L{kx + 26} {kb} Z"/>'
                 f'<rect x="{kx - 44}" y="{kb - 120}" width="30" height="56" rx="8"/>'
                 f'<rect x="{kx + 8}" y="{kb - 58}" width="70" height="34" rx="17" fill="#3a1f3f"/></g>')
    return "".join(o)


def kid(kx, kb, s=1.25):
    """Small child with a backpack carrying a rolled sleeping bag, seen from behind."""
    return (f'<g transform="translate({kx} {kb}) scale({s})"><g fill="#020205"><circle cx="0" cy="-150" r="24"/>'
            f'<path d="M-26 0 L-22 -70 C-34 -105 -26 -125 0 -126 C26 -125 34 -105 22 -70 L26 0 Z"/>'
            f'<rect x="-30" y="-120" width="60" height="62" rx="12" fill="#0c0a14"/></g>'
            f'<rect x="24" y="-66" width="72" height="34" rx="17" fill="#4a2650"/>'
            f'<line x1="40" y1="-66" x2="40" y2="-32" stroke="#2a142e" stroke-width="4"/><line x1="78" y1="-66" x2="78" y2="-32" stroke="#2a142e" stroke-width="4"/></g>'
            f'<ellipse cx="{kx}" cy="{kb + 4}" rx="60" ry="10" fill="#000" opacity="0.6"/>')


def lawn(extra_glow=True):
    return (f'<path d="M0 840 C400 820 800 850 1200 840 C1500 832 1700 850 1920 840 L1920 1080 L0 1080Z" fill="#0d0f1c"/>'
            f'<path d="M880 860 L1040 860 L1180 1080 L740 1080Z" fill="#1a1a28"/>'
            f'{grass(1080, 260, "#05060c", (18, 44))}{grass(930, 160, "#0a0b16")}'
            + (fog(870, "#9aa3c0", 0.10, 90) if extra_glow else ""))


scenes = {}

# S1 — suburban house at night, one warm bedroom window upstairs
scenes["s1"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#night)"/>
{stars(140, 520)}
{moon(1250, 170, 70)}
{tree(470, 860, 1.25)}{tree(1460, 870, 1.1)}
{house_front()}
{lawn()}
<g fill="#05060c">{''.join(f'<rect x="{x}" y="900" width="10" height="70"/>' for x in range(0, 700, 60))}{''.join(f'<rect x="{x}" y="900" width="10" height="70"/>' for x in range(1240, 1920, 60))}
<rect x="0" y="912" width="700" height="8"/><rect x="1240" y="912" width="680" height="8"/></g>
''', DEFS)

# Bedroom-floor POV toward the door
def bedroom(light_gaps=(), light_col=HALL, door_open=False, mom=False, eyes_jenna=False, dark=False):
    wall = "#120e1c" if not dark else "#0b0912"
    floor = "#1a1320" if not dark else "#100b14"
    o = [f'<rect width="{W}" height="{H}" fill="{wall}"/>',
         f'<rect x="0" y="720" width="{W}" height="360" fill="{floor}"/>',
         "".join(f'<line x1="960" y1="720" x2="{x}" y2="1080" stroke="#0c0810" stroke-width="3"/>' for x in range(-800, 2800, 200)),
         # wallpaper stripes
         "".join(f'<rect x="{x}" y="0" width="6" height="720" fill="#18132a" opacity="0.8"/>' for x in range(0, 1920, 80)),
         # poster & shelf left (on edge of crop)
         f'<rect x="560" y="200" width="150" height="200" fill="#1d1830"/><circle cx="635" cy="280" r="40" fill="#2a2140"/>'
         f'<polygon points="590,380 635,320 680,380" fill="#251d3a"/>',
         f'<rect x="1240" y="300" width="150" height="10" fill="#0a0810"/><rect x="1260" y="250" width="30" height="50" fill="#0e0b16"/>'
         f'<circle cx="1330" cy="275" r="22" fill="#0e0b16"/><rect x="1352" y="260" width="20" height="40" fill="#0e0b16"/>']
    # door frame & door
    dx, dy, dw, dh = 820, 180, 320, 540
    o.append(f'<rect x="{dx - 24}" y="{dy - 24}" width="{dw + 48}" height="{dh + 24}" fill="#0a0810"/>')
    if door_open:
        o.append(f'<rect x="{dx}" y="{dy}" width="{dw}" height="{dh}" fill="{HALL}"/>')
        o.append(f'<rect x="{dx}" y="{dy}" width="{dw}" height="{dh}" fill="{HALL}" filter="url(#bb30)" opacity="0.8"/>')
        o.append(f'<polygon points="{dx},{dy} {dx + 70},{dy + 30} {dx + 70},{dy + dh - 10} {dx},{dy + dh}" fill="#24180f"/>')
        o.append(f'<polygon points="{dx},{dy + dh} {dx + dw},{dy + dh} {dx + dw + 380},1080 {dx - 260},1080" fill="{HALL}" opacity="0.16"/>')
        if mom:
            mx = 1010
            o.append(f'<g fill="#07050a"><ellipse cx="{mx}" cy="{dy + 120}" rx="40" ry="50"/>'
                     f'<path d="M{mx - 50} {dy + 92} C{mx - 70} {dy + 160} {mx - 60} {dy + 200} {mx - 40} {dy + 210} L{mx + 40} {dy + 210} C{mx + 60} {dy + 200} {mx + 70} {dy + 160} {mx + 50} {dy + 92} Z"/>'
                     f'<path d="M{mx - 75} {dy + dh} L{mx - 70} {dy + 260} C{mx - 80} {dy + 200} {mx - 40} {dy + 175} {mx} {dy + 175} C{mx + 40} {dy + 175} {mx + 80} {dy + 200} {mx + 70} {dy + 260} L{mx + 75} {dy + dh} Z"/>'
                     f'<path d="M{mx - 70} {dy + 220} C{mx - 120} {dy + 260} {mx - 150} {dy + 230} {mx - 170} {dy + 200}" stroke="#07050a" stroke-width="22" fill="none" stroke-linecap="round"/></g>')
            o.append(f'<polygon points="{mx - 75},{dy + dh} {mx + 75},{dy + dh} {mx + 160},1080 {mx - 160},1080" fill="#000" opacity="0.45"/>')
    else:
        o.append(f'<rect x="{dx}" y="{dy}" width="{dw}" height="{dh}" fill="#1d1420"/>')
        o.append(f'<rect x="{dx + 30}" y="{dy + 30}" width="{dw - 60}" height="210" fill="none" stroke="#130d16" stroke-width="8"/>')
        o.append(f'<rect x="{dx + 30}" y="{dy + 280}" width="{dw - 60}" height="220" fill="none" stroke="#130d16" stroke-width="8"/>')
        o.append(f'<circle cx="{dx + dw - 40}" cy="{dy + 270}" r="11" fill="#8a6c34"/>')
        # light strip under door, with gaps (feet)
        o.append(f'<rect x="{dx}" y="{dy + dh - 10}" width="{dw}" height="10" fill="{light_col}"/>')
        o.append(f'<rect x="{dx - 20}" y="{dy + dh - 16}" width="{dw + 40}" height="22" fill="{light_col}" filter="url(#bb12)" opacity="0.8"/>')
        o.append(f'<polygon points="{dx},{dy + dh} {dx + dw},{dy + dh} {dx + dw + 300},1080 {dx - 300},1080" fill="{light_col}" opacity="0.08"/>')
        for a, b in light_gaps:
            o.append(f'<rect x="{a}" y="{dy + dh - 11}" width="{b - a}" height="12" fill="#050306"/>')
            o.append(f'<polygon points="{a},{dy + dh} {b},{dy + dh} {b + (b - 960) * 1.2:.0f},1080 {a + (a - 960) * 1.2:.0f},1080" fill="#000" opacity="0.55"/>')
    # two sleeping bags in foreground
    o.append(f'<path d="M520 1080 C520 930 560 860 640 850 L900 850 C960 860 980 940 980 1080Z" fill="#3a1d3a"/>')
    o.append(f'<path d="M520 1080 C520 930 560 860 640 850 L900 850 C960 860 980 940 980 1080Z" fill="none" stroke="#1d0e1d" stroke-width="5" stroke-dasharray="20 14"/>')
    o.append(f'<path d="M980 1080 C980 940 1010 870 1080 860 L1330 860 C1400 870 1420 950 1420 1080Z" fill="#1d2d3f"/>')
    o.append(f'<path d="M980 1080 C980 940 1010 870 1080 860 L1330 860 C1400 870 1420 950 1420 1080Z" fill="none" stroke="#0e1620" stroke-width="5" stroke-dasharray="20 14"/>')
    # pillows & heads
    o.append(f'<ellipse cx="760" cy="860" rx="150" ry="40" fill="#2c2433"/><ellipse cx="1200" cy="870" rx="150" ry="40" fill="#24283a"/>')
    o.append(f'<ellipse cx="740" cy="840" rx="60" ry="48" fill="#0b070c"/><path d="M690 830 C700 780 790 780 800 830" fill="#0b070c"/>')
    o.append(f'<ellipse cx="1210" cy="850" rx="60" ry="48" fill="#0b070c"/><path d="M1150 850 C1140 790 1270 780 1275 850 L1300 900 C1260 880 1180 880 1150 850Z" fill="#0b070c"/>')
    if eyes_jenna:
        o.append(f'<g fill="#e8e2d0"><ellipse cx="1190" cy="842" rx="9" ry="5"/><ellipse cx="1228" cy="842" rx="9" ry="5"/></g>')
        o.append(f'<g fill="#000"><circle cx="1190" cy="842" r="3"/><circle cx="1228" cy="842" r="3"/></g>')
    if dark:
        o.append(f'<rect width="{W}" height="{H}" fill="#020108" opacity="0.35"/>')
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#2a3a6a" opacity="0.06"/>')
    return "".join(o)


# S2 — two sleeping bags on the floor, hallway light under the door
scenes["s2"] = svg(bedroom(), DEFS)

# S3 — mom in the doorway, warm hall light behind her
scenes["s3"] = svg(bedroom(door_open=True, mom=True), DEFS)

# S4 — close up of the gap under the door: two dark shapes in the light
def under_door(feet, tint=HALL, extra=""):
    o = [f'<rect width="{W}" height="{H}" fill="#0a0709"/>',
         f'<rect x="300" y="0" width="1320" height="760" fill="url(#doorg)"/>',
         f'<rect x="420" y="80" width="460" height="560" fill="none" stroke="#0d080a" stroke-width="12"/>',
         f'<rect x="1040" y="80" width="460" height="560" fill="none" stroke="#0d080a" stroke-width="12"/>',
         f'<rect x="300" y="760" width="1320" height="34" fill="{tint}"/>',
         f'<rect x="300" y="752" width="1320" height="50" fill="{tint}" filter="url(#bb12)" opacity="0.8"/>',
         f'<polygon points="300,794 1620,794 1980,1080 -60,1080" fill="url(#spill)"/>']
    for a, b in feet:
        o.append(f'<path d="M{a} 794 L{a + 8} 762 L{b - 8} 762 L{b} 794 Z" fill="#040203"/>')
        o.append(f'<polygon points="{a},794 {b},794 {b + (b - 960) * 0.6:.0f},1080 {a + (a - 960) * 0.6:.0f},1080" fill="#000" opacity="0.75"/>')
    o.append(f'<rect x="0" y="794" width="{W}" height="286" fill="#160d12" opacity="0.5"/>')
    o.append("".join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="#000" stroke-width="3" opacity="0.6"/>' for y in (850, 940, 1050)))
    o.append(f'<rect x="0" y="0" width="300" height="794" fill="#060405"/><rect x="1620" y="0" width="300" height="794" fill="#060405"/>')
    o.append(extra)
    return "".join(o)

DOOR_DEFS = DEFS + f'''<linearGradient id="doorg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#140c10"/><stop offset="1" stop-color="#2a1a1c"/></linearGradient>
<linearGradient id="spill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{HALL}" stop-opacity="0.45"/><stop offset="1" stop-color="{HALL}" stop-opacity="0"/></linearGradient>'''
scenes["s4"] = svg(under_door([(800, 920), (1000, 1120)]), DOOR_DEFS)

# S5 — dark bedroom, door shut, two gaps in the light; Jenna's eyes are open
scenes["s5"] = svg(bedroom(light_gaps=[(905, 950), (1010, 1055)], dark=True, eyes_jenna=True), DEFS)

# S6 — grey morning kitchen: pancakes, Jenna smiling too wide, mom watching from the counter
scenes["s6"] = svg(f'''
<rect width="{W}" height="{H}" fill="#262a36"/>
<rect x="600" y="120" width="420" height="330" fill="#8f9bb3"/>
<rect x="600" y="120" width="420" height="330" fill="#a9b6cc" filter="url(#bb30)" opacity="0.6"/>
<line x1="810" y1="120" x2="810" y2="450" stroke="#1a1d27" stroke-width="10"/><line x1="600" y1="285" x2="1020" y2="285" stroke="#1a1d27" stroke-width="10"/>
<rect x="580" y="100" width="460" height="370" fill="none" stroke="#1a1d27" stroke-width="22"/>
<rect x="0" y="560" width="{W}" height="40" fill="#1b1e28"/><rect x="0" y="600" width="{W}" height="480" fill="#161922"/>
<g stroke="#11131a" stroke-width="4">{''.join(f'<line x1="{x}" y1="600" x2="{x}" y2="1080"/>' for x in range(0, 1920, 220))}</g>
<g fill="#0c0d13">
<ellipse cx="1240" cy="250" rx="34" ry="42"/>
<path d="M1190 560 L1196 330 C1196 300 1220 292 1240 292 C1260 292 1284 300 1284 330 L1290 560 Z"/>
<path d="M1196 340 C1170 400 1160 450 1180 520" stroke="#0c0d13" stroke-width="18" fill="none" stroke-linecap="round"/>
<path d="M1284 340 C1310 400 1300 460 1270 500" stroke="#0c0d13" stroke-width="18" fill="none" stroke-linecap="round"/>
</g>
<rect x="420" y="760" width="1080" height="40" fill="#2d2420"/>
<rect x="400" y="790" width="1120" height="300" fill="#1c1614"/>
<ellipse cx="760" cy="770" rx="130" ry="26" fill="#d9d4c8"/><ellipse cx="760" cy="760" rx="90" ry="18" fill="#b47a3c"/><ellipse cx="760" cy="748" rx="86" ry="16" fill="#c98b45"/><ellipse cx="760" cy="736" rx="80" ry="15" fill="#d99a52"/>
<rect x="740" y="728" width="30" height="10" fill="#f3e4a0"/>
<rect x="1120" y="690" width="50" height="80" rx="6" fill="#d6d1c4"/><path d="M1170 705 q30 0 30 25 q0 25 -30 25" stroke="#d6d1c4" stroke-width="10" fill="none"/>
<g fill="#08090d">
<path d="M880 760 L890 600 C895 560 930 540 960 540 C990 540 1025 560 1030 600 L1040 760 Z"/>
<ellipse cx="960" cy="480" rx="64" ry="74"/>
<path d="M890 450 C880 380 1040 380 1030 450 L1050 560 C1030 520 1000 500 960 500 C920 500 890 520 870 560Z"/>
</g>
<g fill="#ece6d6"><ellipse cx="936" cy="470" rx="11" ry="7"/><ellipse cx="986" cy="470" rx="11" ry="7"/></g>
<g fill="#000"><circle cx="936" cy="470" r="4"/><circle cx="986" cy="470" r="4"/></g>
<path d="M922 505 Q961 538 1000 505" stroke="#e6dfcf" stroke-width="5" fill="none" stroke-linecap="round"/>
{fog(600, "#b8c2d6", 0.08, 140)}
<rect width="{W}" height="{H}" fill="#3a4a6a" opacity="0.15"/>
''', DEFS)

# S7 — present day: a child walks up the path to Jenna's house with a sleeping bag
scenes["s7"] = svg(f'''
<rect width="{W}" height="{H}" fill="url(#night)"/>
{stars(120, 480)}
{tree(470, 860, 1.25)}{tree(1460, 870, 1.1)}
{house_front()}
{lawn()}
{kid(960, 1000)}
''', DEFS)

# S7b — final cut: the same gap under the door, lit red, four dark gaps now
scenes["s7b"] = svg(under_door([(640, 750), (820, 930), (1000, 1110), (1180, 1290)],
                    tint="#c2362b",
                    extra=g(960, 790, 260, "#c2362b", 0.25, "bb60")), DOOR_DEFS.replace(HALL, "#c2362b"))

for name, s in scenes.items():
    save(name, s)
print("drew", ", ".join(scenes))
