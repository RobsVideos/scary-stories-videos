"""Scenes for The Sleepwalker."""
import sys, random
sys.path.insert(0, "../../toolkit")
from scenekit import *

R = random.Random(23)
scenes = {}

MOON = "#9fb4e8"
WARM = "#ffb54a"


def hallway(end_door_open=0.0, end_light=0.0, extra="", lamp=True):
    """Narrow apartment hallway in perspective; roommate's door at the far end."""
    boards = "".join(f'<line x1="{960 + k * 40}" y1="640" x2="{960 + k * 190}" y2="1080" stroke="#0d0b12" stroke-width="3"/>' for k in range(-10, 11))
    side_doors = (
        # left wall: my door (near), bathroom (far)
        '<polygon points="250,250 470,345 470,760 250,880" fill="#0e0d16"/>'
        '<polygon points="265,265 455,350 455,755 265,865" fill="#1b1a28"/>'
        '<circle cx="430" cy="560" r="9" fill="#6d6a7c"/>'
        '<polygon points="600,395 690,430 690,690 600,725" fill="#100f19"/>'
        # right wall: coat hooks, picture frame
        '<polygon points="1430,330 1600,270 1600,470 1430,500" fill="#0f0e17"/>'
        '<polygon points="1445,345 1585,295 1585,455 1445,485" fill="#262538"/>'
        '<g fill="#0a0910"><circle cx="1290" cy="420" r="8"/><circle cx="1340" cy="405" r="8"/>'
        '<path d="M1280 420 C1260 520 1270 600 1300 640 L1340 630 C1330 560 1320 480 1300 420Z"/></g>'
    )
    # end door (roommate's), x 860-1060, y 360-640
    if end_door_open > 0:
        gap = 200 * end_door_open
        end = (f'<rect x="860" y="360" width="200" height="280" fill="#05040a"/>'
               f'<rect x="860" y="360" width="{gap:.0f}" height="280" fill="{WARM if end_light else "#05040a"}" opacity="{end_light * 0.55:.2f}"/>'
               f'<polygon points="{860 + gap:.0f},360 1060,360 1060,640 {860 + gap:.0f},640" fill="#211f30"/>'
               f'<polygon points="860,640 {860 + gap:.0f},640 {880 + gap * 2.4:.0f},1080 {760 - gap * 0.2:.0f},1080" fill="{WARM}" opacity="{end_light * 0.12:.2f}"/>')
    else:
        end = ('<rect x="860" y="360" width="200" height="280" fill="#211f30"/>'
               '<rect x="880" y="380" width="160" height="110" fill="none" stroke="#151421" stroke-width="5"/>'
               '<rect x="880" y="505" width="160" height="115" fill="none" stroke="#151421" stroke-width="5"/>'
               '<circle cx="1040" cy="510" r="6" fill="#8d8aa0"/>')
        if end_light:
            end += f'<rect x="860" y="634" width="200" height="8" fill="{WARM}" opacity="{end_light:.2f}"/><rect x="860" y="630" width="200" height="16" fill="{WARM}" opacity="{end_light * 0.6:.2f}" filter="url(#blur8)"/>'
    nightlight = (f'<rect x="1150" y="700" width="26" height="34" rx="6" fill="#ffcf7a"/>'
                  f'{glow(1163, 717, 70, WARM, 0.5)}'
                  f'<ellipse cx="1163" cy="800" rx="160" ry="40" fill="{WARM}" opacity="0.10" filter="url(#blur30)"/>') if lamp else ""
    return f'''
<rect width="{W}" height="{H}" fill="#0b0a12"/>
<polygon points="0,0 860,360 860,640 0,1080" fill="url(#hwL)"/>
<polygon points="1920,0 1060,360 1060,640 1920,1080" fill="url(#hwR)"/>
<polygon points="0,0 1920,0 1060,360 860,360" fill="#08070d"/>
<polygon points="0,1080 860,640 1060,640 1920,1080" fill="#18141c"/>
<g clip-path="url(#hwF)">{boards}</g>
<polygon points="700,1080 880,640 1040,640 1220,1080" fill="#2c2433" opacity="0.6"/>
{side_doors}
{end}
<polygon points="0,0 380,160 380,0" fill="{MOON}" opacity="0.05"/>
{nightlight}
{extra}
{fog(900, "#8e96b8", 0.08, 90)}
'''


HW_DEFS = '''<linearGradient id="hwL" x1="0" x2="1"><stop offset="0" stop-color="#1e1c2c"/><stop offset="1" stop-color="#121120"/></linearGradient>
<linearGradient id="hwR" x1="1" x2="0"><stop offset="0" stop-color="#1e1c2c"/><stop offset="1" stop-color="#121120"/></linearGradient>
<clipPath id="hwF"><polygon points="0,1080 860,640 1060,640 1920,1080"/></clipPath>'''


def walker(cx, base, h=420, body="#c9cfe0", hair="#0c0a10", back=False, arms_fwd=True, op=1.0):
    """A pale sleepwalking girl in a long nightgown, long dark hair."""
    s = h / 420
    def P(dx, dy): return f"{cx + dx * s:.0f} {base - dy * s:.0f}"
    head = f'<ellipse cx="{cx}" cy="{base - 372 * s:.0f}" rx="{27 * s:.0f}" ry="{33 * s:.0f}" fill="{body if not back else hair}"/>'
    if not back:
        hair_back = (f'<path d="M{P(-34, 390)} C{P(-40, 420)} {P(40, 420)} {P(34, 390)} C{P(44, 330)} {P(46, 280)} {P(36, 240)} '
                     f'L{P(-36, 240)} C{P(-46, 280)} {P(-44, 330)} {P(-34, 390)} Z" fill="{hair}"/>')
        hair_p = (f'<path d="M{P(-29, 378)} C{P(-30, 412)} {P(30, 412)} {P(29, 378)} C{P(14, 396)} {P(-14, 396)} {P(-29, 378)} Z" fill="{hair}"/>'
                  f'<path d="M{P(-12, 372)} q{5 * s:.0f} {3 * s:.0f} {10 * s:.0f} 0 M{P(4, 372)} q{5 * s:.0f} {3 * s:.0f} {10 * s:.0f} 0" stroke="#4a4e62" stroke-width="{3 * s:.0f}" fill="none"/>')
    else:
        hair_back = ""
        hair_p = (f'<path d="M{P(-30, 390)} C{P(-36, 420)} {P(36, 420)} {P(30, 390)} C{P(40, 330)} {P(42, 280)} {P(30, 230)} L{P(-30, 230)} C{P(-42, 280)} {P(-40, 330)} {P(-30, 390)} Z" fill="{hair}"/>')
    gown = (f'<path d="M{P(-34, 320)} C{P(-44, 250)} {P(-60, 120)} {P(-78, 10)} L{P(78, 10)} C{P(60, 120)} {P(44, 250)} {P(34, 320)} '
            f'C{P(16, 334)} {P(-16, 334)} {P(-34, 320)} Z" fill="{body}"/>'
            f'<path d="M{P(-10, 300)} C{P(-16, 200)} {P(-24, 100)} {P(-30, 12)}" stroke="#8f96ad" stroke-width="{4 * s:.0f}" fill="none" opacity="0.6"/>'
            f'<path d="M{P(14, 290)} C{P(18, 190)} {P(26, 90)} {P(34, 12)}" stroke="#8f96ad" stroke-width="{4 * s:.0f}" fill="none" opacity="0.6"/>')
    feet = f'<ellipse cx="{cx - 22 * s:.0f}" cy="{base - 4 * s:.0f}" rx="{16 * s:.0f}" ry="{7 * s:.0f}" fill="{body}"/><ellipse cx="{cx + 22 * s:.0f}" cy="{base - 4 * s:.0f}" rx="{16 * s:.0f}" ry="{7 * s:.0f}" fill="{body}"/>'
    if arms_fwd:
        arms = (f'<path d="M{P(-34, 310)} L{P(-58, 220)} L{P(-50, 150)}" stroke="{body}" stroke-width="{15 * s:.0f}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<path d="M{P(34, 310)} L{P(58, 220)} L{P(50, 150)}" stroke="{body}" stroke-width="{15 * s:.0f}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    else:
        arms = (f'<path d="M{P(-34, 310)} L{P(-50, 160)}" stroke="{body}" stroke-width="{15 * s:.0f}" stroke-linecap="round"/>'
                f'<path d="M{P(34, 310)} L{P(50, 160)}" stroke="{body}" stroke-width="{15 * s:.0f}" stroke-linecap="round"/>')
    shade = f'<path d="M{P(20, 320)} C{P(40, 220)} {P(56, 110)} {P(76, 12)} L{P(40, 12)} C{P(30, 120)} {P(20, 220)} {P(10, 320)} Z" fill="#000" opacity="0.25"/>'
    ground = f'<ellipse cx="{cx}" cy="{base}" rx="{110 * s:.0f}" ry="{14 * s:.0f}" fill="#000" opacity="0.5" filter="url(#blur8)"/>'
    return f'<g opacity="{op}">{ground}{hair_back}{gown}{shade}{arms}{feet}{head}{hair_p}</g>'


# S1 — the hallway at night, her door at the end
scenes["s1"] = svg(hallway(end_light=0.8), HW_DEFS)

# S2 — her, shuffling down the hall, eyes half shut
face2 = ('<path d="M948 525 q8 4 16 0 M976 525 q8 4 16 0" stroke="#4a4e62" stroke-width="3" fill="none"/>')
scenes["s2"] = svg(hallway(end_door_open=0.45, end_light=0.9,
                           extra=walker(970, 860, 420)
                           + glow(970, 700, 260, MOON, 0.10)), HW_DEFS)

# S3 — standing at the front door, her back to us
door3 = f'''
<rect width="{W}" height="{H}" fill="#0c0b13"/>
<rect x="0" y="0" width="{W}" height="840" fill="url(#wall3)"/>
<rect x="0" y="840" width="{W}" height="240" fill="#16121b"/>
<g stroke="#0c0a10" stroke-width="3">{''.join(f'<line x1="{x}" y1="840" x2="{x * 1.3 - 288:.0f}" y2="1080"/>' for x in range(0, 1920, 120))}</g>
<rect x="700" y="160" width="520" height="690" fill="#0a0910"/>
<rect x="720" y="180" width="480" height="670" fill="url(#door3)"/>
<rect x="770" y="230" width="380" height="250" fill="none" stroke="#151320" stroke-width="7"/>
<rect x="770" y="520" width="380" height="290" fill="none" stroke="#151320" stroke-width="7"/>
<circle cx="960" cy="330" r="12" fill="#c9d6ff"/>{glow(960, 330, 30, MOON, 0.7)}
<rect x="1130" y="380" width="44" height="26" rx="4" fill="#8d8aa0"/>
<path d="M1150 400 C1120 440 1090 450 1060 430" stroke="#8d8aa0" stroke-width="4" fill="none" stroke-dasharray="8 4"/>
<circle cx="1150" cy="520" r="14" fill="#8d8aa0"/>
<rect x="720" y="844" width="480" height="8" fill="{MOON}" opacity="0.5"/>
<polygon points="720,852 1200,852 1300,1080 620,1080" fill="{MOON}" opacity="0.06"/>
<g fill="#0a0910"><rect x="380" y="560" width="180" height="290" rx="6"/><rect x="380" y="540" width="180" height="26"/>
<path d="M430 540 C420 440 500 440 490 540" stroke="#0a0910" stroke-width="10" fill="none"/></g>
{walker(960, 940, 520, back=True, arms_fwd=False)}
{fog(950, "#8e96b8", 0.08, 80)}
'''
scenes["s3"] = svg(door3, '''<linearGradient id="wall3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d0c15"/><stop offset="1" stop-color="#1e1c2b"/></linearGradient>
<linearGradient id="door3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d1b2a"/><stop offset="1" stop-color="#2c293d"/></linearGradient>''')

# S4 — waking up, she's leaning over my bed
bedroom = f'''
<rect width="{W}" height="{H}" fill="#0b0a12"/>
<rect x="1180" y="120" width="380" height="460" fill="#0e1424"/>
<rect x="1200" y="140" width="340" height="420" fill="url(#win4)"/>
<line x1="1370" y1="140" x2="1370" y2="560" stroke="#0b0a12" stroke-width="10"/>
<line x1="1200" y1="350" x2="1540" y2="350" stroke="#0b0a12" stroke-width="10"/>
{glow(1370, 350, 260, MOON, 0.14)}
<polygon points="1200,560 1540,560 1700,1080 900,1080" fill="{MOON}" opacity="0.05"/>
<g transform="rotate(-12 640 900)">{walker(640, 900, 600, arms_fwd=True)}</g>
<rect x="300" y="620" width="1100" height="140" rx="20" fill="#252638"/>
<rect x="260" y="500" width="50" height="420" rx="8" fill="#0a0910"/>
<rect x="250" y="760" width="1160" height="180" fill="#0e0d16"/>
<rect x="330" y="580" width="260" height="80" rx="34" fill="#3b3d54"/>
<ellipse cx="440" cy="598" rx="58" ry="42" fill="#0d0b11"/>
<path d="M500 640 C700 580 1100 590 1400 630 L1400 760 L500 760 Z" fill="#2f3148"/>
<path d="M510 640 C720 590 1100 598 1400 638" stroke="#474a66" stroke-width="5" fill="none"/>
{glow(560, 420, 180, MOON, 0.12)}
{fog(980, "#8e96b8", 0.07, 90)}
'''
scenes["s4"] = svg(bedroom, f'''<linearGradient id="win4" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c2846"/><stop offset="1" stop-color="#3b4b78"/></linearGradient>''')

# S5 — close-up: my warm hand holding her cold one
hands = f'''
<rect width="{W}" height="{H}" fill="#08070d"/>
{glow(960, 540, 420, "#2a3354", 0.5)}
<g>
<path d="M-40 760 C200 700 520 640 760 600 L900 590 C930 590 940 620 920 640 L790 700 C700 740 400 860 -40 940 Z" fill="#b07a5a"/>
<path d="M-40 760 C200 700 520 640 760 600" stroke="#8a5b42" stroke-width="5" fill="none"/>
</g>
<g>
<path d="M1960 380 C1700 420 1360 470 1120 520 L940 560 C900 570 890 600 910 620 L1050 640 C1200 650 1500 600 1960 560 Z" fill="#c6d0e6"/>
<path d="M1960 380 C1700 420 1360 470 1120 520" stroke="#8f9ab5" stroke-width="5" fill="none"/>
<g fill="#c6d0e6" stroke="#8f9ab5" stroke-width="4">
<rect x="840" y="560" width="160" height="40" rx="20" transform="rotate(10 920 580)"/>
<rect x="830" y="600" width="170" height="40" rx="20" transform="rotate(14 915 620)"/>
<rect x="840" y="640" width="150" height="38" rx="19" transform="rotate(18 915 660)"/>
</g>
</g>
<g fill="#b07a5a" stroke="#8a5b42" stroke-width="4">
<rect x="860" y="600" width="190" height="44" rx="22" transform="rotate(-24 955 622)"/>
<rect x="880" y="645" width="200" height="44" rx="22" transform="rotate(-20 980 667)"/>
<rect x="890" y="690" width="180" height="42" rx="21" transform="rotate(-16 980 711)"/>
<rect x="790" y="530" width="150" height="40" rx="20" transform="rotate(-50 865 550)"/>
</g>
<g fill="#cfe2ff" opacity="0.5">{''.join(f'<circle cx="{R.randint(900, 1400)}" cy="{R.randint(420, 640)}" r="{R.choice([2, 3, 4])}"/>' for _ in range(30))}</g>
{glow(1150, 560, 200, "#9fc0ff", 0.18)}
'''
scenes["s5"] = svg(hands)

# S6 — walking her back down the dark hall (both from behind)
me = (f'<g fill="#07060b"><ellipse cx="760" cy="560" rx="44" ry="52"/>'
      f'<path d="M690 620 C700 600 820 600 830 620 L860 1080 L660 1080 Z"/>'
      f'<path d="M820 660 C860 700 880 740 890 780" stroke="#07060b" stroke-width="34" stroke-linecap="round" fill="none"/></g>')
scenes["s6"] = svg(hallway(end_door_open=0.5, end_light=0.7, lamp=False,
                           extra=walker(965, 800, 330, back=True, arms_fwd=False) + me), HW_DEFS)

# S7 / S7b — tucked into bed; then her eyes are open, smiling
def her_bed(awake):
    face = ('<path d="M846 470 q12 6 24 0 M902 470 q12 6 24 0" stroke="#2a2d3e" stroke-width="4" fill="none"/>'
            '<path d="M868 525 q18 6 36 0" stroke="#2a2d3e" stroke-width="3" fill="none"/>') if not awake else (
            '<ellipse cx="858" cy="470" rx="13" ry="10" fill="#f2f4ff"/><ellipse cx="914" cy="470" rx="13" ry="10" fill="#f2f4ff"/>'
            '<circle cx="860" cy="471" r="6" fill="#0a0910"/><circle cx="916" cy="471" r="6" fill="#0a0910"/>'
            +
            '<path d="M848 518 C870 548 904 548 928 518" stroke="#2a2d3e" stroke-width="5" fill="none"/>'
            '<path d="M856 522 C874 540 902 540 920 522" fill="#0a0910" opacity="0.7"/>')
    return f'''
<rect width="{W}" height="{H}" fill="#0b0a12"/>
<rect x="420" y="110" width="1100" height="560" fill="#11101b"/>
<rect x="560" y="200" width="820" height="420" rx="18" fill="#191827"/>
<rect x="560" y="200" width="820" height="420" rx="18" fill="none" stroke="#0a0910" stroke-width="12"/>
{glow(1500, 520, 200, WARM, 0.25)}
<rect x="1460" y="470" width="60" height="70" rx="8" fill="#ffcf7a" opacity="0.8"/>
<rect x="1430" y="540" width="120" height="260" fill="#0d0c14"/>
<rect x="560" y="560" width="820" height="420" rx="30" fill="#262739"/>
<rect x="640" y="400" width="500" height="170" rx="70" fill="#3e405a"/>
<ellipse cx="887" cy="490" rx="76" ry="92" fill="#c9cfe0"/>
<path d="M806 480 C790 380 980 360 970 480 C960 430 830 420 806 480Z" fill="#0c0a10"/>
<path d="M808 470 C760 520 700 560 660 600 L760 600 C800 570 820 520 820 480Z" fill="#0c0a10"/>
<path d="M966 470 C1010 520 1080 560 1120 600 L1020 600 C980 570 960 520 958 480Z" fill="#0c0a10"/>
{face}
<path d="M520 590 C700 560 1100 560 1420 590 L1440 1080 L500 1080 Z" fill="#33354f"/>
<path d="M520 590 C700 560 1100 560 1420 590" stroke="#4c4f70" stroke-width="10" fill="none"/>
<g stroke="#2a2c42" stroke-width="4" fill="none" opacity="0.8"><path d="M640 700 C760 760 800 900 780 1080"/><path d="M1200 680 C1120 780 1100 900 1130 1080"/></g>
{glow(887, 490, 220, MOON, 0.12)}
{fog(1000, "#8e96b8", 0.06, 90)}
'''
scenes["s7"] = svg(her_bed(False))
scenes["s7b"] = svg(her_bed(True))

# S8 — my phone glowing on the nightstand
phone = f'''
<rect width="{W}" height="{H}" fill="#08070d"/>
<rect x="0" y="720" width="{W}" height="360" fill="#1a1410"/>
<rect x="0" y="720" width="{W}" height="16" fill="#2a2018"/>
<g fill="#0b0910"><rect x="1300" y="260" width="60" height="460"/><path d="M1180 260 L1480 260 L1420 120 L1240 120 Z" fill="#14111a"/></g>
<g transform="rotate(-8 960 600)">
<rect x="770" y="300" width="380" height="560" rx="44" fill="#050507"/>
<rect x="790" y="322" width="340" height="516" rx="30" fill="#0f1830"/>
<text x="960" y="400" text-anchor="middle" font-family="{SANS}" font-size="54" fill="#dfe6ff">2:14</text>
<rect x="808" y="440" width="304" height="200" rx="24" fill="#e9eefc" opacity="0.95"/>
<text x="828" y="478" font-family="{SANS}" font-size="22" font-weight="bold" fill="#1b2040">Maya · 9:02 PM</text>
<text x="828" y="520" font-family="{SANS}" font-size="27" fill="#1b2040">Staying at my</text>
<text x="828" y="556" font-family="{SANS}" font-size="27" fill="#1b2040">mom's tonight!</text>
<text x="828" y="598" font-family="{SANS}" font-size="27" font-weight="bold" fill="#b3261e">Lock up :)</text>
</g>
{glow(960, 580, 360, "#7d9cff", 0.22)}
<ellipse cx="960" cy="880" rx="420" ry="60" fill="#7d9cff" opacity="0.10" filter="url(#blur30)"/>
<rect x="430" y="640" width="120" height="90" rx="10" fill="#14111a"/><rect x="440" y="600" width="100" height="40" rx="8" fill="#1d1823"/>
'''
scenes["s8"] = svg(phone)

# S9 — her door creaks open again; she's coming
scenes["s9"] = svg(hallway(end_door_open=0.75, end_light=0.0, lamp=True,
                           extra=walker(960, 640, 250, body="#aab2c8", arms_fwd=True)
                           + '<rect x="860" y="360" width="200" height="280" fill="#ff3b2f" opacity="0.07"/>'
                           + eyes(960, 451, 16, 3, "#ff3b2f")), HW_DEFS)

for name, s in scenes.items():
    save(name, s)
print("drew", ", ".join(scenes))
