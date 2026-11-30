"""Scenes for The Garage Door."""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *

NIGHT = sky("nsky", "#04060e", "#141a33", "#2c2440")


def house(door_open=0.0, inside_light=False, dents=False, dawn=False, gap_glow=False):
    """Suburban house with attached garage. Garage door spans x 1130..1450, y 560..800."""
    body = "#0a0a12" if not dawn else "#2b2d36"
    trim = "#06060b" if not dawn else "#1d1f27"
    o = []
    # house
    o.append(f'<polygon points="640,800 640,520 880,380 1120,520 1120,800" fill="{body}"/>')
    o.append(f'<polygon points="610,530 880,360 1150,530 1130,540 880,385 630,540" fill="{trim}"/>')
    o.append(f'<rect x="980" y="400" width="44" height="110" fill="{trim}"/>')
    # garage
    o.append(f'<polygon points="1110,800 1110,560 1290,470 1470,560 1470,800" fill="{body}"/>')
    o.append(f'<polygon points="1090,570 1290,455 1490,570 1475,578 1290,478 1105,578" fill="{trim}"/>')
    # garage opening
    gx, gy, gw, gh = 1140, 590, 300, 210
    o.append(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" fill="#020203"/>')
    if inside_light:
        o.append(glow(1290, 615, 70, "#ffd27a", 0.7))
        o.append('<circle cx="1290" cy="612" r="9" fill="#ffe7b0"/>')
        o.append('<polygon points="1290,612 1180,800 1400,800" fill="#ffd27a" opacity="0.10"/>')
    # door (rolls up from bottom)
    dh = gh * (1 - door_open)
    if dh > 0:
        dcol = "#1a1b26" if not dawn else "#5b5e69"
        line = "#0c0c14" if not dawn else "#3d404a"
        o.append(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{dh:.0f}" fill="{dcol}"/>')
        y = gy + 52
        while y < gy + dh - 4:
            o.append(f'<line x1="{gx}" y1="{y}" x2="{gx + gw}" y2="{y}" stroke="{line}" stroke-width="4"/>')
            y += 52
        if dents:
            for cx, cy, r in ((1230, 700, 26), (1300, 735, 30), (1360, 690, 22), (1265, 650, 18), (1330, 770, 20)):
                o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*0.8:.0f}" fill="#7d808c" opacity="0.55"/>')
                o.append(f'<ellipse cx="{cx-4}" cy="{cy-4}" rx="{r*0.55:.0f}" ry="{r*0.45:.0f}" fill="#9a9dab" opacity="0.6"/>')
                o.append(f'<path d="M{cx-r} {cy+r*0.6:.0f} q{r} {r*0.5:.0f} {2*r} 0" stroke="#2e3039" stroke-width="3" fill="none"/>')
        if gap_glow:
            o.append(f'<rect x="{gx}" y="{gy+dh-6:.0f}" width="{gw}" height="6" fill="#ff3b2f" opacity="0.8"/>')
            o.append(glow(1290, gy + dh, 60, "#ff3b2f", 0.35))
    # front door + windows
    o.append(f'<rect x="760" y="650" width="70" height="150" fill="{trim}"/>')
    o.append('<circle cx="818" cy="728" r="4" fill="#8a6a2e"/>')
    if not dawn:
        o.append(lit_window(900, 610, 90, 90))
        o.append(f'<rect x="680" y="600" width="60" height="80" fill="#12131c"/>')
    else:
        o.append(f'<rect x="900" y="610" width="90" height="90" fill="#3d404c"/>')
    o.append(f'<rect x="830" y="455" width="70" height="60" fill="{"#12131c" if not dawn else "#3d404c"}"/>')
    # driveway
    o.append(f'<polygon points="1140,800 1440,800 1640,1080 1000,1080" fill="{"#15151f" if not dawn else "#45474f"}"/>')
    return "".join(o)


def ground(dawn=False):
    g1 = "#100e1d" if not dawn else "#2a2d31"
    g2 = "#07060d" if not dawn else "#1c1e22"
    return (f'<path d="M0 790 C500 780 1300 800 1920 785 L1920 1080 L0 1080Z" fill="{g1}"/>'
            f'{grass(1080, 260, g2, (18, 44))}')


# S1 — the rental house at night
s1 = f'''
<rect width="{W}" height="{H}" fill="url(#nsky)"/>{stars(150, 520)}{moon(1560, 210, 80)}
<path d="M0 700 C400 660 800 690 1200 670 C1500 660 1700 680 1920 670 L1920 800 L0 800Z" fill="#0d0c19"/>
{dead_tree(520, 800, 380)}
{house()}
{ground()}
{''.join(f'<rect x="{x}" y="770" width="10" height="60" fill="#08070d"/>' for x in range(1520, 1920, 70))}
<rect x="1520" y="782" width="400" height="7" fill="#08070d"/>
{fog(800, op=0.12)}
'''
save("s1", svg(s1, NIGHT))

# S2 — remote clipped to the car visor, with the rule
s2 = f'''
<rect width="{W}" height="{H}" fill="#06070c"/>
<polygon points="200,330 1720,330 1880,900 40,900" fill="#0f1424"/>
<polygon points="200,330 1720,330 1880,900 40,900" fill="url(#ws)"/>
<rect x="760" y="560" width="400" height="260" fill="#1a1b26"/>
{''.join(f'<line x1="760" y1="{y}" x2="1160" y2="{y}" stroke="#0c0c14" stroke-width="4"/>' for y in range(612, 820, 52))}
<polygon points="0,0 1920,0 1920,330 0,330" fill="#0a0a10"/>
<path d="M560 330 L560 120 Q560 90 590 90 L1330 90 Q1360 90 1360 120 L1360 330Z" fill="#1c1a20"/>
<path d="M560 330 L560 120 Q560 90 590 90 L1330 90 Q1360 90 1360 120 L1360 330Z" fill="none" stroke="#0a090c" stroke-width="6"/>
<rect x="700" y="150" width="230" height="130" rx="18" fill="#2b2a31"/>
<rect x="720" y="168" width="190" height="94" rx="12" fill="#1a191e"/>
<circle cx="780" cy="215" r="26" fill="#3a3942"/><circle cx="850" cy="215" r="26" fill="#3a3942"/>
<circle cx="890" cy="180" r="6" fill="#ff3b2f"/>{glow(890, 180, 18, "#ff3b2f", 0.6)}
<rect x="680" y="140" width="22" height="150" fill="#5b5a62"/>
<g transform="rotate(-3 1130 220)">
<rect x="990" y="130" width="300" height="200" fill="#d8cfb6"/>
<rect x="990" y="130" width="300" height="200" fill="#000" opacity="0.15"/>
<rect x="1110" y="120" width="60" height="22" fill="#a9a08a" opacity="0.8"/>
<text x="1140" y="205" text-anchor="middle" font-family="{SERIF}" font-size="34" fill="#2a1d18" font-weight="bold">LEAVE IT</text>
<text x="1140" y="250" text-anchor="middle" font-family="{SERIF}" font-size="34" fill="#2a1d18" font-weight="bold">OPEN</text>
<text x="1140" y="295" text-anchor="middle" font-family="{SERIF}" font-size="22" fill="#7a1c1c">until sunrise</text>
</g>
<path d="M0 900 L1920 900 L1920 1080 L0 1080Z" fill="#050508"/>
<path d="M0 900 Q960 860 1920 900" stroke="#15151c" stroke-width="10" fill="none"/>
<circle cx="560" cy="1000" r="170" fill="none" stroke="#111117" stroke-width="40"/>
{glow(1140, 230, 220, "#ffd9a0", 0.08)}
'''
save("s2", svg(s2, '<linearGradient id="ws" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a2240" stop-opacity="0.6"/><stop offset="1" stop-color="#000" stop-opacity="0.3"/></linearGradient>'))

# S3 — waking at night, clock, window
s3 = f'''
<rect width="{W}" height="{H}" fill="#0a0b13"/>
<rect x="1080" y="170" width="380" height="440" fill="#141a33"/>
{''.join(f'<circle cx="{x}" cy="{y}" r="2" fill="#dfe3f5" opacity="0.5"/>' for x, y in ((1150,230),(1300,260),(1400,210),(1220,330),(1380,380)))}
<rect x="1080" y="170" width="380" height="440" fill="none" stroke="#05060a" stroke-width="18"/>
<line x1="1270" y1="170" x2="1270" y2="610" stroke="#05060a" stroke-width="10"/>
<line x1="1080" y1="390" x2="1460" y2="390" stroke="#05060a" stroke-width="10"/>
<polygon points="1080,610 1460,610 1560,1080 900,1080" fill="#7f8db8" opacity="0.06"/>
<path d="M1040 150 C1060 400 1020 600 1050 760 L990 760 C980 560 1000 360 990 150Z" fill="#141420"/>
<path d="M1500 150 C1480 400 1520 600 1490 760 L1550 760 C1560 560 1540 360 1550 150Z" fill="#141420"/>
<rect x="0" y="760" width="{W}" height="320" fill="#07070c"/>
<path d="M300 700 L900 700 L920 900 L280 900Z" fill="#1b1c2a"/>
<path d="M280 760 Q600 700 920 770 L920 900 L280 900Z" fill="#232438"/>
<ellipse cx="420" cy="720" rx="110" ry="40" fill="#2c2d42"/>
<rect x="560" y="600" width="230" height="150" rx="14" fill="#0c0c12"/>
<rect x="580" y="625" width="190" height="90" rx="8" fill="#140405"/>
<text x="675" y="696" text-anchor="middle" font-family="{MONO}" font-size="64" fill="#ff3b2f">3:12</text>
{glow(675, 670, 110, "#ff3b2f", 0.25)}
<polygon points="1460,560 1560,520 1560,600 1460,590" fill="#ffd27a" opacity="0.0"/>
{glow(1380, 560, 60, "#ffd27a", 0.35)}
'''
save("s3", svg(s3))

# S4 — through the kitchen window: garage door open onto darkness
s4 = f'''
<rect width="{W}" height="{H}" fill="url(#nsky)"/>{stars(80, 420)}
{house(door_open=1.0, inside_light=True)}
{ground()}
<ellipse cx="1290" cy="830" rx="300" ry="70" fill="#aab3c8" opacity="0.18" filter="url(#blur30)"/>
{fog(840, op=0.16)}
<rect x="0" y="0" width="{W}" height="{H}" fill="none" stroke="#050407" stroke-width="360"/>
<rect x="180" y="180" width="1560" height="720" fill="none" stroke="#0b0910" stroke-width="30"/>
<line x1="960" y1="180" x2="960" y2="900" stroke="#0b0910" stroke-width="22"/>
<rect x="0" y="900" width="{W}" height="180" fill="#120e10"/>
<rect x="0" y="895" width="{W}" height="22" fill="#1e171a"/>
<path d="M300 900 q10 -70 40 -80 q30 10 40 80z" fill="#0b090c"/>
'''
save("s4", svg(s4, NIGHT))

# S5 — finger on the wall button
s5 = f'''
<rect width="{W}" height="{H}" fill="url(#wall5)"/>
<rect x="840" y="330" width="190" height="290" rx="16" fill="#cfc7b4"/>
<rect x="840" y="330" width="190" height="290" rx="16" fill="#000" opacity="0.45"/>
<rect x="885" y="400" width="100" height="100" rx="14" fill="#bdb5a2"/>
<rect x="885" y="400" width="100" height="100" rx="14" fill="#000" opacity="0.35"/>
<circle cx="935" cy="450" r="10" fill="#ff3b2f"/>{glow(935, 450, 40, "#ff3b2f", 0.6)}
<g fill="#0a0708">
<path d="M1700 1080 L1380 700 C1340 650 1300 620 1240 610 L1150 600 C1120 598 1110 620 1130 640 L1200 655 L1180 690 C1170 720 1190 750 1230 760 L1290 770 L1560 1080Z"/>
<path d="M1185 598 L966 440 C944 426 920 452 938 472 L1145 648Z"/>
<ellipse cx="1180" cy="700" rx="45" ry="28"/>
<ellipse cx="1200" cy="740" rx="45" ry="26"/>
<ellipse cx="1230" cy="775" rx="42" ry="24"/>
<path d="M1250 610 C1210 560 1160 545 1130 560 C1110 572 1125 590 1150 595Z"/>
</g>
{glow(940, 470, 280, "#ffd9a0", 0.07)}
'''
save("s5", svg(s5, '<linearGradient id="wall5" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#14131a"/><stop offset="1" stop-color="#26232b"/></linearGradient>'))

# S6 — door closed; red gap, something behind it
s6 = f'''
<rect width="{W}" height="{H}" fill="url(#nsky)"/>{stars(80, 420)}
{house(door_open=0.0, gap_glow=True)}
{ground()}
{fog(820, op=0.14)}
'''
save("s6", svg(s6, NIGHT))
# closer look: garage door filling the panel, scrape marks + shadow fingers under the gap
door = "".join(f'<line x1="560" y1="{y}" x2="1360" y2="{y}" stroke="#0c0c14" stroke-width="8"/>' for y in range(240, 860, 140))
s6b = f'''
<rect width="{W}" height="{H}" fill="#06060a"/><rect x="0" y="640" width="{W}" height="440" fill="#0d0c14"/>
<g transform="translate(0 -230)">
<rect x="480" y="80" width="960" height="40" fill="#0a0a10"/>
<rect x="520" y="110" width="880" height="760" fill="#05050a"/>
<rect x="560" y="120" width="800" height="740" fill="#1a1b26"/>
{door}
<rect x="560" y="858" width="800" height="8" fill="#ff3b2f" opacity="0.85"/>
{glow(960, 865, 120, "#ff3b2f", 0.4)}
<rect x="0" y="866" width="{W}" height="214" fill="#0d0c14"/>
<polygon points="560,866 1360,866 1600,1080 320,1080" fill="url(#spill)"/>
<g fill="#020103">{''.join(f'<path d="M{x} 862 q10 60 -6 110 q-12 10 -18 -4 q8 -50 0 -106z"/>' for x in (880, 920, 960, 1000))}</g>
</g>
'''
save("s6b", svg(s6b, '<linearGradient id="spill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff3b2f" stop-opacity="0.55"/><stop offset="1" stop-color="#ff3b2f" stop-opacity="0"/></linearGradient>'))

# S7 — gray morning, neighbor at the fence, dents pushed OUT of the door
s7 = f'''
<rect width="{W}" height="{H}" fill="url(#dsky)"/>
{house(door_open=0.0, dents=True, dawn=True)}
{ground(dawn=True)}
<rect x="1500" y="740" width="420" height="10" fill="#1c1e22"/><rect x="1500" y="770" width="420" height="10" fill="#1c1e22"/>
{''.join(f'<rect x="{x}" y="720" width="12" height="100" fill="#1c1e22"/>' for x in range(1500, 1920, 80))}
<g fill="#121317">
<ellipse cx="1600" cy="560" rx="34" ry="40"/>
<path d="M1545 800 L1550 640 C1550 610 1570 600 1600 600 C1630 600 1650 610 1652 640 L1660 800Z"/>
<path d="M1648 640 L1680 740" stroke="#121317" stroke-width="18" stroke-linecap="round"/>
<path d="M1680 740 L1690 830" stroke="#2a2420" stroke-width="7"/>
</g>
{fog(820, color="#cfd2d8", op=0.18)}
'''
save("s7", svg(s7, sky("dsky", "#2a2d3a", "#5a5d6a", "#8a7f7a")))

# S8 — bedroom door from the bed; fingers under the door
s8 = f'''
<rect width="{W}" height="{H}" fill="#08070b"/><rect x="0" y="620" width="{W}" height="460" fill="#0e0b0d"/>
<g transform="translate(0 -230)">
<rect x="640" y="120" width="640" height="720" fill="#1a1516"/>
<rect x="700" y="180" width="230" height="260" fill="none" stroke="#0e0b0c" stroke-width="10"/>
<rect x="990" y="180" width="230" height="260" fill="none" stroke="#0e0b0c" stroke-width="10"/>
<rect x="700" y="500" width="230" height="290" fill="none" stroke="#0e0b0c" stroke-width="10"/>
<rect x="990" y="500" width="230" height="290" fill="none" stroke="#0e0b0c" stroke-width="10"/>
<circle cx="1240" cy="490" r="14" fill="#8a6a2e"/>
<rect x="610" y="100" width="30" height="740" fill="#0e0b0c"/><rect x="1280" y="100" width="30" height="740" fill="#0e0b0c"/>
<rect x="610" y="90" width="700" height="30" fill="#0e0b0c"/>
<rect x="640" y="840" width="640" height="12" fill="#c2362b"/>
{glow(960, 846, 140, "#c2362b", 0.45)}
<g stroke="#3a2c2a" stroke-width="3" opacity="0.8">{''.join(f'<line x1="{x}" y1="700" x2="{x+12}" y2="830"/>' for x in (760, 780, 800, 1100, 1120))}</g>
<rect x="0" y="852" width="{W}" height="228" fill="#0e0b0d"/>
<polygon points="640,852 1280,852 1560,1080 360,1080" fill="url(#spill8)"/>
<g fill="#020103">{''.join(f'<path d="M{x} 852 q10 60 -6 110 q-12 10 -18 -4 q8 -50 0 -106z"/>' for x in (820, 850, 880, 910, 1030, 1060, 1090))}</g>
</g>
<path d="M0 1000 Q960 970 1920 1000 L1920 1080 L0 1080Z" fill="#1b1a26"/>
'''
save("s8", svg(s8, '<linearGradient id="spill8" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c2362b" stop-opacity="0.55"/><stop offset="1" stop-color="#c2362b" stop-opacity="0"/></linearGradient>'))
print("ok")
