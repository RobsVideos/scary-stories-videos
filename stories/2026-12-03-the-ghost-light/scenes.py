"""Scenes for The Ghost Light."""
import sys, math; sys.path.insert(0, "../../toolkit")
from scenekit import *

_save = save
def save(name, markup):
    """Use wide filter regions so soft glows never clip into squares."""
    _save(name, markup.replace("url(#blur30)", "url(#bL30)").replace("url(#blur60)", "url(#bL60)"))

DEFS = (sky("nsky", "#03040a", "#0f1226", "#241a2c")
        + '<linearGradient id="curt" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3a0a10"/><stop offset="0.5" stop-color="#6e1520"/><stop offset="1" stop-color="#2a060b"/></linearGradient>'
        + '<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d9b46a"/><stop offset="0.5" stop-color="#8e6a2c"/><stop offset="1" stop-color="#4a3414"/></linearGradient>'
        + '<linearGradient id="floorG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#140c08"/><stop offset="1" stop-color="#2e1d12"/></linearGradient>'
        + '<radialGradient id="pool" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffd58a" stop-opacity="0.55"/><stop offset="1" stop-color="#ffd58a" stop-opacity="0"/></radialGradient>'
        + '<linearGradient id="seatG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a1a22"/><stop offset="1" stop-color="#3a0b10"/></linearGradient>'
        + '<linearGradient id="panel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3a3d44"/><stop offset="1" stop-color="#16181c"/></linearGradient>'
        + '<linearGradient id="brick" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a0f10"/><stop offset="1" stop-color="#2a1716"/></linearGradient>'
        + '<filter id="bL30" x="-3" y="-3" width="7" height="7"><feGaussianBlur stdDeviation="30"/></filter><filter id="bL60" x="-3" y="-3" width="7" height="7"><feGaussianBlur stdDeviation="60"/></filter>'
        + '<filter id="blur4"><feGaussianBlur stdDeviation="4"/></filter><filter id="blur14"><feGaussianBlur stdDeviation="14"/></filter>')


def curtain_folds(x0, x1, y0, y1, n, dark="#1c0408"):
    out = []
    step = (x1 - x0) / n
    for k in range(n):
        x = x0 + k * step + step / 2
        out.append(f'<path d="M{x:.0f} {y0} C{x+8:.0f} {y0+(y1-y0)*.4:.0f} {x-8:.0f} {y0+(y1-y0)*.7:.0f} {x+4:.0f} {y1}" stroke="{dark}" stroke-width="{step*.28:.0f}" fill="none" opacity="0.7"/>')
    return "".join(out)


def ghost_light(x, base, h=420, lit=True, s=1.0):
    """Caged bare bulb on a tall pole with a tripod base."""
    top = base - h * s
    out = [f'<g stroke="#0c0806" stroke-linecap="round" fill="none">',
           f'<line x1="{x}" y1="{base - 40*s}" x2="{x - 70*s}" y2="{base}" stroke-width="{9*s}"/>',
           f'<line x1="{x}" y1="{base - 40*s}" x2="{x + 70*s}" y2="{base}" stroke-width="{9*s}"/>',
           f'<line x1="{x}" y1="{base - 40*s}" x2="{x + 10*s}" y2="{base + 14*s}" stroke-width="{8*s}"/>',
           f'<line x1="{x}" y1="{base - 40*s}" x2="{x}" y2="{top + 40*s}" stroke-width="{10*s}"/></g>']
    if lit:
        out.append(f'<circle cx="{x}" cy="{top}" r="{260*s}" fill="#ffcf7a" opacity="0.18" filter="url(#bL60)"/>')
        out.append(f'<circle cx="{x}" cy="{top}" r="{70*s}" fill="#ffe2a0" opacity="0.8" filter="url(#bL30)"/>')
        out.append(f'<ellipse cx="{x}" cy="{top}" rx="{22*s}" ry="{28*s}" fill="#fff6dc"/>')
    else:
        out.append(f'<ellipse cx="{x}" cy="{top}" rx="{22*s}" ry="{28*s}" fill="#2a2620"/>')
    # cage
    out.append(f'<g stroke="#1a130c" stroke-width="{3*s}" fill="none">'
               + "".join(f'<path d="M{x} {top - 46*s} C{x + k*s} {top - 30*s} {x + k*s} {top + 30*s} {x} {top + 44*s}"/>' for k in (-40, -18, 18, 40))
               + f'<ellipse cx="{x}" cy="{top}" rx="{36*s}" ry="{8*s}"/></g>')
    out.append(f'<rect x="{x - 12*s}" y="{top + 38*s}" width="{24*s}" height="{18*s}" fill="#1a130c"/>')
    return "".join(out)


def proscenium(dark=False):
    """Stage seen from the house: gold arch, curtains, stage floor. Opening spans x 560..1360, y 180..700."""
    op = 0.25 if dark else 1.0
    return f'''
<rect x="0" y="0" width="{W}" height="{H}" fill="#0a0507"/>
<g opacity="{op}">
<rect x="460" y="90" width="1000" height="640" fill="url(#gold)"/>
<rect x="500" y="130" width="920" height="600" fill="#0a0507"/>
<path d="M500 130 h920 v70 C1300 240 1120 210 960 230 C800 210 620 240 500 200z" fill="url(#curt)"/>
<path d="M500 130 L500 730 L640 730 C600 560 640 330 600 200z" fill="url(#curt)"/>
<path d="M1420 130 L1420 730 L1280 730 C1320 560 1280 330 1320 200z" fill="url(#curt)"/>
{curtain_folds(500, 640, 200, 730, 4)}{curtain_folds(1280, 1420, 200, 730, 4)}
</g>'''


def seat_rows_back(n=7, heads=False, head_op=0.35):
    """Rows of seat backs seen from behind (back of house looking at stage)."""
    out = []
    for r in range(n):
        t = r / (n - 1)
        y = 760 + t * t * 300
        sw = 70 + t * 110; sh = 50 + t * 80
        gap = sw * 0.12
        span = 1300 + t * 1400
        x0 = 960 - span / 2
        k = 0
        x = x0
        col = f'#{int(14 + t*10):02x}0{int(6 + t*4):x}0{int(8+t*3):x}'
        while x < x0 + span:
            if abs(x + sw/2 - 960) > sw * 0.7:  # centre aisle
                bend = ((x + sw/2 - 960) / span) ** 2 * 60
                yy = y - bend
                out.append(f'<rect x="{x:.0f}" y="{yy:.0f}" width="{sw:.0f}" height="{sh*2:.0f}" rx="{sw*.25:.0f}" fill="#1a090c"/>')
                out.append(f'<path d="M{x+6:.0f} {yy+6:.0f} h{sw-12:.0f}" stroke="#3a1015" stroke-width="{2+t*3:.1f}" opacity="0.6"/>')
                if heads and (k * 7 + r * 3) % 11 != 0:
                    hr = sw * 0.27
                    out.append(f'<ellipse cx="{x + sw/2 + ((k*13)%9 - 4)*t:.0f}" cy="{yy - hr*0.9:.0f}" rx="{hr:.0f}" ry="{hr*1.2:.0f}" fill="#8e98b4" opacity="{head_op*(0.5+0.5*(1-t)):.2f}"/>')
                    out.append(f'<path d="M{x + sw*.12:.0f} {yy+2:.0f} C{x + sw*.2:.0f} {yy - hr*.6:.0f} {x + sw*.8:.0f} {yy - hr*.6:.0f} {x + sw*.88:.0f} {yy+2:.0f}z" fill="#8e98b4" opacity="{head_op*0.6*(0.5+0.5*(1-t)):.2f}"/>')
            x += sw + gap; k += 1
    # draw far rows first: reverse order so near rows overlap
    return "".join(out)


def seat_facing(x, y, sw, folded_down, lit=1.0, ghost=False):
    """A theater seat facing the viewer."""
    out = [f'<rect x="{x}" y="{y}" width="{sw}" height="{sw*0.95:.0f}" rx="{sw*.18:.0f}" fill="url(#seatG)"/>',
           f'<rect x="{x + sw*.1:.0f}" y="{y + sw*.1:.0f}" width="{sw*.8:.0f}" height="{sw*.7:.0f}" rx="{sw*.14:.0f}" fill="#8a2029" opacity="0.6"/>']
    if folded_down:
        out.append(f'<path d="M{x - sw*.02:.0f} {y + sw*.9:.0f} h{sw*1.04:.0f} l{sw*.06:.0f} {sw*.32:.0f} h{-sw*1.16:.0f}z" fill="#9a2630"/>')
        out.append(f'<path d="M{x + sw*.15:.0f} {y + sw*1.0:.0f} C{x + sw*.35:.0f} {y + sw*1.12:.0f} {x + sw*.65:.0f} {y + sw*1.12:.0f} {x + sw*.85:.0f} {y + sw*1.0:.0f}" stroke="#4a0d14" stroke-width="{sw*.04:.1f}" fill="none"/>')
    else:
        out.append(f'<rect x="{x + sw*.06:.0f}" y="{y + sw*.82:.0f}" width="{sw*.88:.0f}" height="{sw*.22:.0f}" rx="{sw*.06:.0f}" fill="#4a0d14"/>')
    out.append(f'<rect x="{x - sw*.08:.0f}" y="{y + sw*.55:.0f}" width="{sw*.08:.0f}" height="{sw*.75:.0f}" fill="#1a0e0a"/>')
    if ghost:
        out.append(f'<ellipse cx="{x + sw/2:.0f}" cy="{y + sw*.35:.0f}" rx="{sw*.3:.0f}" ry="{sw*.55:.0f}" fill="#c9d3ee" opacity="0.07" filter="url(#blur14)"/>')
    if lit < 1:
        out.append(f'<rect x="{x - sw*.1:.0f}" y="{y}" width="{sw*1.2:.0f}" height="{sw*1.4:.0f}" fill="#000" opacity="{1-lit:.2f}"/>')
    return "".join(out)


def stage_floor(y0=700):
    boards = "".join(f'<line x1="{960 + (x-960)*0.35:.0f}" y1="{y0}" x2="{x}" y2="{H}" stroke="#0e0805" stroke-width="3"/>' for x in range(-900, 2900, 130))
    return (f'<polygon points="0,{H} 300,{y0} 1620,{y0} 1920,{H}" fill="url(#floorG)"/>'
            f'<g clip-path="url(#stg)">{boards}</g>')


STG = '<clipPath id="stg"><polygon points="0,1080 300,700 1620,700 1920,1080"/></clipPath>'

# s1 — the ghost light alone on the empty stage
save("s1", svg(f'''
<rect width="{W}" height="{H}" fill="#070405"/>
<rect x="300" y="0" width="1320" height="700" fill="#0b0607"/>
<path d="M300 0 L300 700 L560 700 C500 480 560 220 480 0z" fill="url(#curt)" opacity="0.9"/>
<path d="M1620 0 L1620 700 L1360 700 C1420 480 1360 220 1440 0z" fill="url(#curt)" opacity="0.9"/>
{curtain_folds(300, 540, 0, 700, 5)}{curtain_folds(1380, 1620, 0, 700, 5)}
<path d="M300 0 h1320 v90 C1400 140 1150 110 960 130 C770 110 520 140 300 90z" fill="url(#curt)"/>
{stage_floor()}
<ellipse cx="960" cy="900" rx="520" ry="120" fill="url(#pool)"/>
<rect x="0" y="0" width="300" height="1080" fill="#050303"/><rect x="1620" y="0" width="300" height="1080" fill="#050303"/>
{ghost_light(960, 900, 480)}
<ellipse cx="960" cy="905" rx="90" ry="16" fill="#000" opacity="0.5" filter="url(#blur8)"/>
{fog(720, "#c8b28a", 0.08, 80)}
''', DEFS + STG))

# s2 — the stage manager backstage, by the light board, pointing at the house switch
save("s2", svg(f'''
<rect width="{W}" height="{H}" fill="#08070a"/>
<g stroke="#121015" stroke-width="6">{''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}"/>' for x in range(500, 1500, 140))}</g>
<g stroke="#1c1a20" stroke-width="2">{''.join(f'<line x1="{x}" y1="0" x2="{x + 30}" y2="700"/>' for x in range(560, 1460, 70))}</g>
<rect x="0" y="880" width="{W}" height="200" fill="#0d0b0e"/>
<rect x="1010" y="300" width="300" height="420" rx="10" fill="url(#panel)"/>
<rect x="1030" y="320" width="260" height="380" rx="6" fill="#1d2025"/>
{''.join(f'<rect x="{1055 + i*60}" y="380" width="30" height="110" rx="6" fill="#0c0d10"/><rect x="{1058 + i*60}" y="{392 if i else 440}" width="24" height="40" rx="5" fill="#9a9ca4"/>' for i in range(4))}
<rect x="1050" y="520" width="220" height="40" rx="4" fill="#e6dcc0"/>
<text x="1160" y="550" text-anchor="middle" font-family="{SANS}" font-weight="bold" font-size="28" fill="#7a1a1a">HOUSE</text>
<rect x="1050" y="590" width="220" height="80" rx="4" fill="#0c0d10"/>
<circle cx="1100" cy="630" r="14" fill="#ff3b2f"/>{glow(1100, 630, 40, "#ff3b2f", 0.5)}
<circle cx="1160" cy="630" r="14" fill="#3a1010"/><circle cx="1220" cy="630" r="14" fill="#3a1010"/>
<circle cx="1160" cy="200" r="260" fill="#4a5a8a" opacity="0.10" filter="url(#blur60)"/>
<path d="M1100 130 h120 l-30 50 h-60z" fill="#1a1a20"/><ellipse cx="1160" cy="182" rx="32" ry="8" fill="#9fb0e0" opacity="0.8"/>
<polygon points="1130,182 1190,182 1320,720 1000,720" fill="#9fb0e0" opacity="0.06"/>
{figure(780, 900, 560, "#030204")}
<path d="M800 470 L990 470" stroke="#030204" stroke-width="18" stroke-linecap="round"/>
<rect x="700" y="560" width="70" height="95" rx="4" fill="#d8cfb6" opacity="0.85" transform="rotate(-8 735 600)"/>
{fog(900, "#8890b0", 0.06, 60)}
''', DEFS))

# s3 — the old theater outside, marquee dark, rain
bulbs = "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#ffd27a"/>' for x in range(620, 1310, 30) for y in (360, 560)) \
      + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#ffd27a"/>' for x in (610, 1310) for y in range(380, 560, 30))
rain = "".join(f'<line x1="{x}" y1="{y}" x2="{x - 8}" y2="{y + 38}" stroke="#9fb0d8" stroke-width="2" opacity="0.35"/>' for x, y in ((rnd.randint(0, W), rnd.randint(0, H)) for _ in range(260)))
save("s3", svg(f'''
<rect width="{W}" height="{H}" fill="url(#nsky)"/>
{stars(40, 300, 0.4)}
<rect x="380" y="80" width="1160" height="820" fill="url(#brick)"/>
<g stroke="#0e0708" stroke-width="2" opacity="0.6">{''.join(f'<line x1="380" y1="{y}" x2="1540" y2="{y}"/>' for y in range(100, 900, 26))}</g>
<path d="M380 80 h1160 v-20 l-60 -40 h-1040 l-60 40z" fill="#120a0b"/>
<rect x="880" y="100" width="160" height="220" fill="#0a0607"/>
<text x="960" y="200" text-anchor="middle" font-family="{SERIF}" font-size="56" fill="#3a2a20" letter-spacing="10" transform="rotate(90 960 200)">ROYAL</text>
<polygon points="560,340 1360,340 1400,580 520,580" fill="#140c0c"/>
<rect x="600" y="350" width="720" height="220" fill="#1c1210"/>
<g opacity="0.35">{bulbs}</g>
<rect x="650" y="400" width="620" height="120" fill="#e9e0c6"/>
<text x="960" y="490" text-anchor="middle" font-family="{SANS}" font-weight="bold" font-size="82" fill="#1a1414" letter-spacing="14">CLOSED</text>
<rect x="520" y="580" width="880" height="24" fill="#0a0607"/>
<g fill="#0b0708">{''.join(f'<rect x="{x}" y="640" width="140" height="260"/>' for x in (600, 780, 1000, 1180))}</g>
<g fill="#3a2a18" opacity="0.6">{''.join(f'<rect x="{x + 20}" y="660" width="100" height="120"/>' for x in (600, 780, 1000, 1180))}</g>
<rect x="0" y="900" width="{W}" height="180" fill="#07060a"/>
<g opacity="0.12" filter="url(#blur14)"><rect x="650" y="925" width="620" height="40" fill="#e9e0c6"/></g>
{glow(960, 470, 300, "#ffcf7a", 0.06)}
{rain}
{fog(900, "#8890b0", 0.10, 70)}
''', DEFS))

# s4 / s5 — back of the house in the dark; then the seats are full
def dark_house(heads):
    exitl = (f'<rect x="230" y="420" width="120" height="44" rx="4" fill="#2a0606"/>'
             f'<text x="290" y="453" text-anchor="middle" font-family="{SANS}" font-weight="bold" font-size="30" fill="#ff3b2f">EXIT</text>{glow(290, 442, 120, "#ff3b2f", 0.35)}')
    return svg(f'''
{proscenium(dark=True)}
<rect x="500" y="130" width="920" height="600" fill="#040203"/>
<polygon points="0,700 {W},700 {W},{H} 0,{H}" fill="#060304"/>
{exitl}
<rect x="1560" y="420" width="120" height="44" rx="4" fill="#1a0505"/>
<text x="1620" y="453" text-anchor="middle" font-family="{SANS}" font-weight="bold" font-size="30" fill="#a52a22">EXIT</text>{glow(1620, 442, 90, "#ff3b2f", 0.2)}
{seat_rows_back(7, heads, 0.28)}
<ellipse cx="960" cy="1040" rx="80" ry="30" fill="#ffcf7a" opacity="0.05" filter="url(#blur30)"/>
{fog(760, "#6a6f88", 0.10 if heads else 0.06, 90)}
''', DEFS)

save("s4", dark_house(False))
save("s5", dark_house(True))

# s6 — the house-light lever, a hand reaching
save("s6", svg(f'''
<rect width="{W}" height="{H}" fill="#060507"/>
<rect x="560" y="120" width="800" height="840" rx="20" fill="url(#panel)"/>
<rect x="600" y="160" width="720" height="760" rx="10" fill="#1b1e23"/>
{''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="#55585e"/>' for x in (590, 1330) for y in (150, 930))}
<rect x="640" y="200" width="640" height="80" rx="6" fill="#e6dcc0"/>
<text x="960" y="258" text-anchor="middle" font-family="{SANS}" font-weight="bold" font-size="52" fill="#7a1a1a" letter-spacing="12">HOUSE LIGHTS</text>
<rect x="860" y="340" width="200" height="460" rx="20" fill="#0b0c0f"/>
<rect x="900" y="370" width="120" height="400" rx="14" fill="#16181c"/>
<text x="960" y="335" text-anchor="middle" font-family="{SANS}" font-size="30" fill="#9a9ca4">ON</text>
<text x="960" y="840" text-anchor="middle" font-family="{SANS}" font-size="30" fill="#9a9ca4">OFF</text>
<rect x="915" y="640" width="90" height="120" rx="12" fill="#a8aab2"/>
<rect x="915" y="640" width="90" height="20" rx="8" fill="#d8dae0"/>
<circle cx="1200" cy="420" r="16" fill="#3a1010"/><circle cx="1200" cy="480" r="16" fill="#ff3b2f"/>{glow(1200, 480, 50, "#ff3b2f", 0.5)}
<g fill="#020203">
<path d="M1500 1080 C1380 960 1200 860 1060 790 C1030 775 1020 745 1045 735 C1075 725 1100 740 1120 750 L1040 690 C1015 672 1030 640 1060 655 L1150 715 L1080 650 C1060 630 1080 600 1110 620 L1190 690 L1140 640 C1125 620 1145 595 1170 612 L1270 710 C1360 760 1460 820 1700 1080z"/>
</g>
<circle cx="960" cy="560" r="420" fill="#8a9ac8" opacity="0.06" filter="url(#blur60)"/>
''', DEFS))

# s7 — from the stage: ghost light back on, every seat empty
rows7 = []
for r in range(6):
    t = r / 5
    sw = int(150 - t * 95); y = int(640 - t * 330)
    lit = max(0.15, 1 - t * 0.85)
    gap = int(sw * 0.15); span = 1500 - int(t * 300)
    x = 960 - span // 2
    while x < 960 + span // 2:
        if abs(x + sw / 2 - 960) > sw * 0.6:
            rows7.append((r, seat_facing(x, y, sw, False, lit)))
        x += sw + gap
s7_seats = "".join(s for r, s in sorted(rows7, key=lambda a: -a[0]))
save("s7", svg(f'''
<rect width="{W}" height="{H}" fill="#050304"/>
<path d="M0 120 C400 60 1520 60 1920 120 L1920 230 C1520 180 400 180 0 230z" fill="#120809"/>
<path d="M0 230 C400 180 1520 180 1920 230 L1920 250 C1520 200 400 200 0 250z" fill="url(#gold)" opacity="0.4"/>
{s7_seats}
<rect x="0" y="850" width="{W}" height="230" fill="url(#floorG)"/>
<rect x="0" y="845" width="{W}" height="10" fill="#8e6a2c" opacity="0.5"/>
<ellipse cx="960" cy="560" rx="900" ry="420" fill="#ffcf7a" opacity="0.07" filter="url(#blur60)"/>
{ghost_light(1240, 1060, 360, s=1.0)}
''', DEFS))

# s8 — every seat folded down
rows8 = []
for r in range(3):
    sw = [300, 230, 175][r]; y = [560, 330, 160][r]
    lit = [1.0, 0.75, 0.5][r]
    x = 960 - (sw * 1.12) * 2.5 - (r % 2) * sw * 0.5
    for k in range(7):
        rows8.append((r, seat_facing(int(x), y, sw, True, lit, ghost=True)))
        x += sw * 1.12
s8_seats = "".join(s for r, s in sorted(rows8, key=lambda a: -a[0]))
save("s8", svg(f'''
<rect width="{W}" height="{H}" fill="#070405"/>
{s8_seats}
<ellipse cx="960" cy="700" rx="700" ry="360" fill="#ffcf7a" opacity="0.06" filter="url(#blur60)"/>
{fog(980, "#c9d3ee", 0.08, 90)}
''', DEFS))

# s9 — the narrator alone, center stage, in the ghost light; the dark house full in front
save("s9", svg(f'''
{proscenium()}
{stage_floor(700) if False else ''}
<polygon points="500,730 1420,730 1420,600 500,600" fill="#1a110b"/>
<ellipse cx="960" cy="690" rx="260" ry="50" fill="url(#pool)"/>
<circle cx="960" cy="460" r="300" fill="#ffcf7a" opacity="0.10" filter="url(#blur60)"/>
{ghost_light(1060, 700, 300, s=0.7)}
{figure(930, 700, 260, "#0a0606")}
<polygon points="0,730 {W},730 {W},{H} 0,{H}" fill="#060304"/>
{seat_rows_back(7, True, 0.45)}
{eyes(560, 820, 22, 5)}{eyes(1420, 870, 26, 6)}
{fog(760, "#6a6f88", 0.10, 90)}
''', DEFS))
print("ok")
