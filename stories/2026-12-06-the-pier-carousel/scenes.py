"""The Pier Carousel — scenes drawn with toolkit/scenekit.py plus custom SVG."""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *
import math

rr = random.Random(11)


def horse(x, y, s=1.0, body="#d9d2c2", saddle="#8c1c1c", mane="#3a2a20", flip=False, op=1.0, pole_top=None, pole_bot=None, pole="#c9a24a", extra=""):
    """A prancing carousel horse centred on (x, y), facing right (or left if flip)."""
    sx = -s if flip else s
    pt = pole_top if pole_top is not None else y - 260 * s
    pb = pole_bot if pole_bot is not None else y + 200 * s
    return f'''<g opacity="{op}">
<line x1="{x}" y1="{pt}" x2="{x}" y2="{pb}" stroke="{pole}" stroke-width="{max(4, 9 * s):.0f}"/>
<g transform="translate({x} {y}) scale({sx} {s})">
<path d="M-95 -10 C-150 -10 -170 40 -160 90 C-150 60 -130 30 -100 20 Z" fill="{mane}"/>
<path d="M-70 20 L-120 70 L-105 115 L-90 112 L-100 75 L-50 35 Z" fill="{body}"/>
<path d="M-40 25 L-60 95 L-40 140 L-25 135 L-42 95 L-20 30 Z" fill="{body}"/>
<path d="M60 20 L120 40 L150 0 L165 10 L130 60 L55 45 Z" fill="{body}"/>
<path d="M40 25 L95 75 L110 50 L123 58 L100 98 L30 50 Z" fill="{body}"/>
<ellipse cx="0" cy="0" rx="105" ry="44" fill="{body}"/>
<path d="M60 -20 L95 -115 L135 -112 L105 -5 Z" fill="{body}"/>
<path d="M95 -118 C120 -140 160 -120 190 -95 C200 -85 190 -70 178 -72 L120 -80 Z" fill="{body}"/>
<path d="M100 -128 L108 -160 L120 -128 Z" fill="{body}"/>
<path d="M92 -120 C70 -90 70 -50 58 -15 L72 -12 C85 -50 92 -85 110 -112 Z" fill="{mane}"/>
<circle cx="148" cy="-104" r="5" fill="#111"/>
<path d="M-40 -40 C-20 -55 25 -55 45 -40 L40 5 L-35 5 Z" fill="{saddle}"/>
<path d="M-50 -2 L55 -2" stroke="#c9a24a" stroke-width="6"/>
<path d="M120 -82 L60 -40" stroke="#c9a24a" stroke-width="4"/>
{extra}
</g></g>'''


def bulbs(y, x0, x1, n, color="#ffd27a", r=7, on=True):
    out = []
    for i in range(n):
        x = x0 + (x1 - x0) * i / (n - 1)
        if on:
            out.append(f'<circle cx="{x:.0f}" cy="{y}" r="{r}" fill="{color}"/><circle cx="{x:.0f}" cy="{y}" r="{r * 3}" fill="{color}" opacity="0.35" filter="url(#blur8)"/>')
        else:
            out.append(f'<circle cx="{x:.0f}" cy="{y}" r="{r}" fill="#2a2520"/>')
    return "".join(out)


def carousel(cx=960, lit=True, light="#ffd27a", horses=True, covered=False, tint=None, ghost=False, new_horse=False):
    """The carousel seen from the boardwalk: canopy, valance with bulbs, centre column, platform, horses."""
    roof_c = "#5a1f22" if lit else "#1a1418"
    stripe = "#d8cfbd" if lit else "#24202a"
    out = []
    # glow behind
    if lit:
        out.append(f'<ellipse cx="{cx}" cy="560" rx="760" ry="380" fill="{light}" opacity="0.18" filter="url(#blur60)"/>')
    # platform
    out.append(f'<ellipse cx="{cx}" cy="840" rx="640" ry="70" fill="{"#3a2a1f" if lit else "#141018"}"/>')
    out.append(f'<rect x="{cx - 640}" y="840" width="1280" height="40" fill="{"#241913" if lit else "#0c0a10"}"/>')
    out.append(f'<ellipse cx="{cx}" cy="880" rx="640" ry="70" fill="{"#241913" if lit else "#0c0a10"}"/>')
    # centre column with mirrored panels
    col = "#7a5a2a" if lit else "#1d1820"
    out.append(f'<rect x="{cx - 120}" y="440" width="240" height="400" fill="{col}"/>')
    for i in range(3):
        px = cx - 105 + i * 72
        out.append(f'<rect x="{px}" y="470" width="62" height="200" rx="6" fill="{"#c9b68a" if lit else "#221d26"}" opacity="0.8"/>')
        out.append(f'<rect x="{px}" y="700" width="62" height="110" rx="6" fill="{"#5a1f22" if lit else "#18141c"}"/>')
    # horses (back row smaller & darker, front row big)
    if horses:
        back = "#9a917f" if lit else "#1f1b22"
        for hx, flip in ((cx - 330, True), (cx + 330, False)):
            out.append(horse(hx, 620, 0.6, body=back, saddle="#5a1f22" if lit else "#151116", mane="#2a2018", flip=flip, pole_top=440, pole_bot=845, pole="#a68840" if lit else "#2b2630"))
        front = "#e6dfcf" if lit else "#2a2530"
        sad = ["#8c1c1c", "#1e4a6b", "#2f5a2a"] if lit else ["#1a1519"] * 3
        out.append(horse(cx - 470, 700, 0.95, body=front, saddle=sad[0], flip=False, pole_top=430, pole_bot=890, pole="#c9a24a" if lit else "#2e2832"))
        out.append(horse(cx + 470, 680, 0.95, body=front, saddle=sad[2], flip=True, pole_top=430, pole_bot=890, pole="#c9a24a" if lit else "#2e2832"))
        if ghost:
            rider = ('<g opacity="1"><ellipse cx="-5" cy="-100" rx="120" ry="150" fill="#9fd0ff" opacity="0.3" filter="url(#blur30)"/><ellipse cx="-5" cy="-150" rx="30" ry="36" fill="#e4f1ff" opacity="0.85"/>'
                     '<path d="M-40 -110 C-30 -125 20 -125 30 -110 L35 -30 L-45 -30 Z" fill="#cfe4ff" opacity="0.75"/>'
                     '<path d="M25 -105 L70 -170 L85 -165" stroke="#cfe4ff" stroke-width="14" stroke-linecap="round" fill="none" opacity="0.8"/>'
                     '<path d="M-35 -30 L-10 40" stroke="#cfe4ff" stroke-width="16" stroke-linecap="round" opacity="0.7"/>'
                     '<ellipse cx="-5" cy="-100" rx="110" ry="140" fill="#9fd0ff" opacity="0.18" filter="url(#blur30)"/></g>')
            out.append(horse(cx, 710, 1.1, body="#f4f1ea", saddle=sad[1], flip=False, pole_top=430, pole_bot=900, extra=rider))
        elif new_horse:
            plate = ('<path d="M-38 -38 C-18 -52 22 -52 42 -38" stroke="#e8c46a" stroke-width="5" fill="none"/>'
                     '<rect x="-48" y="-14" width="100" height="34" rx="5" fill="#e8c46a"/><rect x="-48" y="-14" width="100" height="34" rx="5" fill="#ffd27a" opacity="0.5" filter="url(#blur8)"/>'
                     '<g stroke="#5a1010" stroke-width="3" stroke-linecap="round">'
                     '<path d="M-38 3 c6 -10 10 -10 12 0 m6 -8 l0 14 m6 -14 l8 14 l6 -14 m8 0 c-8 0 -8 14 0 14 m8 -14 l0 14 l10 0 m6 -14 l8 14 m0 -14 l-8 14"/></g>')
            out.append(horse(cx, 710, 1.1, body="#141014", saddle="#7a0f12", mane="#050304", flip=False, pole_top=430, pole_bot=900, pole="#c9a24a", extra=plate))
            out.append(eyes(cx + 160, 710 - 116, gap=4, r=5))
        else:
            out.append(horse(cx, 710, 1.1, body=front, saddle=sad[1], flip=False, pole_top=430, pole_bot=900, pole="#c9a24a" if lit else "#2e2832"))
    # canopy roof (cone) with stripes
    out.append(f'<polygon points="{cx},200 {cx - 700},420 {cx + 700},420" fill="{roof_c}"/>')
    for k in range(-6, 7, 2):
        out.append(f'<polygon points="{cx},200 {cx + k * 100},420 {cx + (k + 1) * 100},420" fill="{stripe}" opacity="0.9"/>')
    out.append(f'<rect x="{cx - 6}" y="140" width="12" height="70" fill="{"#c9a24a" if lit else "#1d1820"}"/>')
    out.append(f'<path d="M{cx + 6} 145 L{cx + 60} 160 L{cx + 6} 175 Z" fill="{"#8c1c1c" if lit else "#1d1820"}"/>')
    # valance with scallops
    out.append(f'<rect x="{cx - 700}" y="420" width="1400" height="50" fill="{"#8a6a2a" if lit else "#18141c"}"/>')
    sc = "".join(f'<path d="M{x} 470 a50 32 0 0 0 100 0 Z" fill="{"#5a1f22" if lit else "#141018"}"/>' for x in range(cx - 700, cx + 700, 100))
    out.append(sc)
    out.append(bulbs(445, cx - 680, cx + 680, 24, light, on=lit))
    out.append(bulbs(330, cx - 390, cx + 390, 12, light, r=5, on=lit))
    if covered:
        out = [f'<ellipse cx="{cx}" cy="880" rx="640" ry="70" fill="#0c0a10"/>',
               f'<path d="M{cx} 180 C{cx - 300} 260 {cx - 640} 380 {cx - 720} 470 C{cx - 690} 640 {cx - 700} 780 {cx - 660} 880 '
               f'C{cx - 300} 930 {cx + 300} 930 {cx + 660} 880 C{cx + 710} 760 {cx + 690} 620 {cx + 730} 470 C{cx + 620} 380 {cx + 300} 260 {cx} 180 Z" fill="#2b2a33"/>',
               f'<path d="M{cx} 180 C{cx - 250} 270 {cx - 520} 400 {cx - 600} 480 C{cx - 560} 650 {cx - 600} 780 {cx - 540} 890" stroke="#3a3946" stroke-width="10" fill="none"/>',
               f'<path d="M{cx} 180 C{cx + 250} 270 {cx + 520} 400 {cx + 600} 480 C{cx + 580} 650 {cx + 560} 780 {cx + 520} 890" stroke="#3a3946" stroke-width="10" fill="none"/>',
               f'<path d="M{cx - 720} 470 C{cx - 360} 530 {cx + 360} 530 {cx + 730} 470" stroke="#1b1a22" stroke-width="14" fill="none"/>',
               f'<path d="M{cx - 200} 300 C{cx - 120} 360 {cx - 260} 520 {cx - 180} 700" stroke="#1d1c24" stroke-width="6" fill="none" opacity="0.8"/>',
               f'<path d="M{cx + 160} 320 C{cx + 260} 420 {cx + 140} 560 {cx + 230} 760" stroke="#1d1c24" stroke-width="6" fill="none" opacity="0.8"/>',
               f'<path d="M{cx + 660} 870 L{cx + 760} 900 L{cx + 700} 850 Z" fill="#2b2a33"/>',
               f'<line x1="{cx - 640}" y1="880" x2="{cx - 760}" y2="960" stroke="#6b6450" stroke-width="3"/>',
               f'<line x1="{cx + 640}" y1="880" x2="{cx + 760}" y2="960" stroke="#6b6450" stroke-width="3"/>']
    if tint:
        out.append(f'<rect width="{W}" height="{H}" fill="{tint}" opacity="0.18"/>')
    return "".join(out)


def ocean(y0, moonx=None, col="#0d1424"):
    waves = "".join(f'<path d="M{x} {y} q30 -10 60 0" stroke="#4a5a7a" stroke-width="2" fill="none" opacity="{rr.uniform(.2, .5):.2f}"/>'
                    for x, y in ((rr.randint(0, W), rr.randint(y0 + 10, H)) for _ in range(120)))
    shine = ""
    if moonx:
        shine = "".join(f'<rect x="{moonx - rr.randint(20, 120)}" y="{y}" width="{rr.randint(60, 240)}" height="4" fill="#e8e2cc" opacity="{rr.uniform(.15, .45):.2f}"/>' for y in range(y0 + 8, H, 14))
    return f'<rect x="0" y="{y0}" width="{W}" height="{H - y0}" fill="{col}"/>{waves}{shine}'


def pier_deck(y=880, col="#1b1512"):
    planks = "".join(f'<line x1="0" y1="{yy}" x2="{W}" y2="{yy}" stroke="#0b0907" stroke-width="3"/>' for yy in range(y + 20, H, 28))
    rail = "".join(f'<rect x="{x}" y="{y - 80}" width="10" height="80" fill="#0e0b0a"/>' for x in range(0, W, 110))
    return f'<rect x="0" y="{y}" width="{W}" height="{H - y}" fill="{col}"/>{planks}{rail}<rect x="0" y="{y - 84}" width="{W}" height="10" fill="#0e0b0a"/>'


SKY = sky("sky", "#04060e", "#141a33", "#2a2440")

# s1 — the pier at night, carousel at the far end under canvas
piles = "".join(f'<rect x="{x}" y="640" width="12" height="{120 + (x % 50)}" fill="#07070c"/>' for x in range(200, 1500, 70))
save("s1", svg(f'''
<rect width="{W}" height="{H}" fill="url(#sky)"/>
{stars(170, 560)}
{moon(1420, 220, 90)}
{ocean(640, 1420)}
<polygon points="0,700 1500,600 1500,640 0,760" fill="#120f12"/>
<polygon points="0,760 1500,640 1500,652 0,790" fill="#07070c"/>
{piles}
<g transform="translate(1330 0)">
<rect x="-190" y="560" width="380" height="50" fill="#0c0b10"/>
<path d="M-200 565 C-210 500 -170 470 -150 455 L0 360 L150 455 C170 470 210 500 200 565 Z" fill="#23222c"/>
<path d="M0 360 L-60 565 M0 360 L60 565" stroke="#15141b" stroke-width="5"/>
<path d="M-200 470 C-100 500 100 500 200 470" stroke="#0b0b10" stroke-width="8" fill="none"/>
<rect x="-4" y="330" width="8" height="34" fill="#23222c"/>
</g>
<polygon points="1100,612 1560,600 1560,640 1100,660" fill="#120f12"/>
<g fill="#07070c">
<rect x="260" y="560" width="10" height="160"/><rect x="230" y="552" width="70" height="14"/>
<rect x="700" y="545" width="10" height="120"/><rect x="672" y="537" width="66" height="12"/>
</g>
{glow(265, 570, 40, "#ffb54a", 0.8)}
<circle cx="265" cy="572" r="10" fill="#ffd59a"/>
{fog(700, "#9aa6c4", 0.12, 120)}
''', SKY))

# s2 — the control booth lever with the old man's tag
save("s2", svg(f'''
<rect width="{W}" height="{H}" fill="url(#wood)"/>
<g stroke="#120c09" stroke-width="3" opacity="0.6">{''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}"/>' for x in range(0, W, 120))}</g>
<rect x="640" y="260" width="640" height="620" rx="18" fill="#2a2c2c"/>
<rect x="660" y="280" width="600" height="580" rx="12" fill="#3a3d3b"/>
<g fill="#1d1f1f"><circle cx="700" cy="320" r="10"/><circle cx="1220" cy="320" r="10"/><circle cx="700" cy="820" r="10"/><circle cx="1220" cy="820" r="10"/></g>
<rect x="890" y="430" width="70" height="330" rx="20" fill="#141515"/>
<g transform="rotate(-18 925 700)">
<rect x="912" y="360" width="26" height="340" rx="10" fill="url(#steel)"/>
<circle cx="925" cy="350" r="42" fill="#8c1c1c"/><circle cx="912" cy="338" r="12" fill="#e06a5a" opacity="0.6"/>
</g>
<circle cx="760" cy="400" r="26" fill="#2a1010"/><circle cx="760" cy="400" r="16" fill="#5a1414"/>
<circle cx="1120" cy="400" r="26" fill="#102a12"/><circle cx="1120" cy="400" r="16" fill="#1d5a22"/>
<path d="M1040 520 L1060 520 L1080 600" stroke="#cfc3a0" stroke-width="3" fill="none"/>
<g transform="rotate(6 1150 650)">
<rect x="1060" y="590" width="200" height="120" rx="6" fill="#d8ccaa"/>
<circle cx="1080" cy="610" r="7" fill="#3a3d3b"/>
<text x="1165" y="645" text-anchor="middle" font-family="{SERIF}" font-size="26" fill="#2a1a10" font-style="italic">let it play.</text>
<text x="1165" y="685" text-anchor="middle" font-family="{SERIF}" font-size="22" fill="#7a1414" font-style="italic">never stop it.</text>
</g>
<ellipse cx="960" cy="560" rx="520" ry="360" fill="#ffcf8a" opacity="0.10" filter="url(#blur60)"/>
<circle cx="960" cy="120" r="200" fill="#ffcf8a" opacity="0.12" filter="url(#blur60)"/>
''', '''<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1e140f"/><stop offset="1" stop-color="#0f0a08"/></linearGradient>
<linearGradient id="steel" x1="0" x2="1"><stop offset="0" stop-color="#5a5e60"/><stop offset="0.5" stop-color="#c9cfd2"/><stop offset="1" stop-color="#4a4e50"/></linearGradient>'''))

# s3 — the covered carousel in the wind
gusts = "".join(f'<path d="M{rr.randint(-200, 1800)} {rr.randint(150, 800)} c120 -20 240 20 360 0" stroke="#aab3c8" stroke-width="2" fill="none" opacity="{rr.uniform(.1, .3):.2f}"/>' for _ in range(26))
save("s3", svg(f'''
<rect width="{W}" height="{H}" fill="url(#sky)"/>
{stars(80, 400, 0.4)}
{ocean(700, None, "#0a101c")}
{carousel(960, lit=False, covered=True)}
{pier_deck(900)}
{gusts}
{fog(860, "#aab3c8", 0.14)}
''', SKY))

# s4 — the carousel lit, turning, empty
save("s4", svg(f'''
<rect width="{W}" height="{H}" fill="url(#sky)"/>
{stars(80, 300, 0.4)}
{ocean(700, None, "#0a101c")}
{carousel(960, lit=True)}
{pier_deck(930)}
<path d="M200 640 C600 700 1300 700 1720 640" stroke="#ffd27a" stroke-width="3" fill="none" opacity="0.25" filter="url(#blur8)"/>
{fog(900, "#ffcf8a", 0.10)}
''', SKY))

# s5 — my hand on the lever, the lit carousel blurred behind
save("s5", svg(f'''
<rect width="{W}" height="{H}" fill="#0b0810"/>
<g filter="url(#blur30)" opacity="0.8">{carousel(960, lit=True, horses=True)}</g>
<rect width="{W}" height="{H}" fill="#000" opacity="0.25"/>
<rect x="780" y="560" width="300" height="600" rx="20" fill="#1b1c1d"/>
<g transform="rotate(-18 930 900)">
<rect x="917" y="560" width="26" height="340" rx="10" fill="url(#steel)"/>
<circle cx="930" cy="550" r="44" fill="#8c1c1c"/>
</g>
<g fill="#080608">
<path d="M1260 1080 C1200 900 1120 760 1020 640 L960 560 C940 530 960 505 990 520 L1060 600 C1080 560 1110 540 1140 560 C1150 530 1185 525 1200 555 C1215 535 1250 540 1255 570 L1270 700 C1320 800 1400 920 1440 1080 Z"/>
</g>
<path d="M1000 540 L1060 600" stroke="#2a2124" stroke-width="3"/>
<ellipse cx="900" cy="560" rx="220" ry="160" fill="#ffd27a" opacity="0.10" filter="url(#blur60)"/>
''', '''<linearGradient id="steel" x1="0" x2="1"><stop offset="0" stop-color="#5a5e60"/><stop offset="0.5" stop-color="#c9cfd2"/><stop offset="1" stop-color="#4a4e50"/></linearGradient>'''))

# s6 — the old man riding the white horse, waving
save("s6", svg(f'''
<rect width="{W}" height="{H}" fill="url(#sky)"/>
{ocean(700, None, "#0a101c")}
{carousel(960, lit=True, ghost=True)}
{pier_deck(930)}
{glow(960, 560, 120, "#9fd0ff", 0.25)}
{fog(900, "#9fd0ff", 0.10)}
''', SKY))

# s7 — stopped, dark, empty again
save("s7", svg(f'''
<rect width="{W}" height="{H}" fill="url(#sky)"/>
{stars(120, 360, 0.5)}
{ocean(700, None, "#0a101c")}
{carousel(960, lit=False)}
{pier_deck(930)}
{fog(860, "#aab3c8", 0.16, 140)}
''', SKY))

# s8 — the phone call at dawn
save("s8", svg(f'''
<rect width="{W}" height="{H}" fill="url(#dawn)"/>
<rect x="1200" y="140" width="420" height="520" fill="#6a7090" opacity="0.5"/>
<line x1="1410" y1="140" x2="1410" y2="660" stroke="#120f14" stroke-width="12"/>
<line x1="1200" y1="400" x2="1620" y2="400" stroke="#120f14" stroke-width="12"/>
<rect x="1190" y="130" width="440" height="540" fill="none" stroke="#120f14" stroke-width="18"/>
<polygon points="0,720 1920,720 1920,1080 0,1080" fill="#1c1512"/>
<g stroke="#0e0a08" stroke-width="3" opacity="0.7">{''.join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(760, 1080, 60))}</g>
<g transform="translate(960 760) rotate(-8)">
<rect x="-120" y="-220" width="240" height="440" rx="34" fill="#0b0b0d"/>
<rect x="-104" y="-196" width="208" height="392" rx="18" fill="#122230"/>
<rect x="-104" y="-196" width="208" height="392" rx="18" fill="#7fc0ff" opacity="0.18"/>
<circle cx="0" cy="-90" r="44" fill="#2e4a60"/><circle cx="0" cy="-104" r="16" fill="#9ab8cc"/><path d="M-26 -62 C-20 -84 20 -84 26 -62 Z" fill="#9ab8cc"/>
<rect x="-70" y="-20" width="140" height="18" rx="9" fill="#cfe2f0" opacity="0.8"/>
<rect x="-50" y="12" width="100" height="12" rx="6" fill="#cfe2f0" opacity="0.4"/>
<circle cx="-50" cy="130" r="30" fill="#c0392b"/><circle cx="50" cy="130" r="30" fill="#2ecc71"/>
</g>
<ellipse cx="960" cy="760" rx="260" ry="320" fill="#7fc0ff" opacity="0.18" filter="url(#blur60)"/>
<rect x="420" y="640" width="260" height="90" rx="12" fill="#2a1f19"/>
<path d="M450 640 C450 560 650 560 650 640" fill="none" stroke="#2a1f19" stroke-width="16"/>
''', '''<linearGradient id="dawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a1822"/><stop offset="1" stop-color="#3a2e34"/></linearGradient>'''))

# s9 — thirty-two horses: the new black one with my name on the saddle
save("s9", svg(f'''
<rect width="{W}" height="{H}" fill="url(#sky9)"/>
{ocean(700, None, "#120a10")}
{carousel(960, lit=True, light="#ff5a4a", new_horse=True, tint="#7a0f12")}
{pier_deck(930, "#1a0e0e")}
{glow(1000, 650, 160, "#ff3b2f", 0.18)}
{fog(900, "#ff8a7a", 0.10)}
''', sky("sky9", "#07030a", "#2a0e18", "#3a1018")))
print("drew scenes")
