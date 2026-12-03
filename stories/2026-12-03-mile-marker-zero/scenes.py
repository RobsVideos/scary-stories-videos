"""Scenes for Mile Marker Zero."""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *

DEFS = (sky("dsk", "#04050c", "#141a33", "#3a2a3e")
        + sky("dusk", "#0a0a18", "#2a1b33", "#6a2f2a")
        + sky("dawn", "#05070f", "#16203a", "#3b3550")
        + '<linearGradient id="road" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c0c12"/><stop offset="1" stop-color="#1c1b22"/></linearGradient>'
        + '<linearGradient id="beamG" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#fff3cf" stop-opacity="0.38"/><stop offset="1" stop-color="#fff3cf" stop-opacity="0"/></linearGradient>'
        + '<linearGradient id="dash" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#121016"/><stop offset="1" stop-color="#050407"/></linearGradient>'
        + '<filter id="blur4"><feGaussianBlur stdDeviation="4"/></filter><filter id="blur14"><feGaussianBlur stdDeviation="14"/></filter>')

GREEN = "#1f6b45"


def marker(x, y, w, num, lit=1.0):
    """Green mile-marker sign on a post. (x, y) is the top-left of the sign; number in white."""
    h = w * 1.6
    out = [f'<rect x="{x + w*.44:.0f}" y="{y + h:.0f}" width="{w*.12:.0f}" height="{h*1.25:.0f}" fill="#2a2d33"/>',
           f'<rect x="{x}" y="{y}" width="{w}" height="{h:.0f}" rx="{w*.08:.0f}" fill="{GREEN}"/>',
           f'<rect x="{x + w*.07:.0f}" y="{y + w*.07:.0f}" width="{w*.86:.0f}" height="{h - w*.14:.0f}" rx="{w*.05:.0f}" fill="none" stroke="#e9f1ea" stroke-width="{w*.035:.1f}"/>',
           f'<text x="{x + w/2:.0f}" y="{y + h*.30:.0f}" text-anchor="middle" font-family="{SANS}" font-weight="bold" font-size="{w*.2:.0f}" fill="#e9f1ea">MILE</text>']
    fs = w * (0.62 if len(str(num)) < 2 else 0.5)
    out.append(f'<text x="{x + w/2:.0f}" y="{y + h*.78:.0f}" text-anchor="middle" font-family="{SANS}" font-weight="bold" font-size="{fs:.0f}" fill="#e9f1ea">{num}</text>')
    if lit < 1:
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h:.0f}" fill="#000" opacity="{1-lit:.2f}"/>')
    return "".join(out)


def mesas(y, color, seed_shift=0):
    return (f'<path d="M0 {y} L180 {y} L230 {y-120} L420 {y-130} L470 {y} L760 {y} L800 {y-60} L900 {y-66} L930 {y} '
            f'L1280 {y} L1330 {y-150} L1560 {y-160} L1610 {y-40} L1700 {y-44} L1740 {y} L1920 {y} L1920 {y+60} L0 {y+60}Z" fill="{color}"/>')


def road(vx, vy, wbot=1500, ybot=1080):
    """Straight road vanishing at (vx, vy)."""
    l, r = 960 - wbot / 2, 960 + wbot / 2
    out = [f'<polygon points="{vx-6},{vy} {vx+6},{vy} {r},{ybot} {l},{ybot}" fill="url(#road)"/>']
    # edge lines
    out.append(f'<line x1="{vx-5}" y1="{vy}" x2="{l+60}" y2="{ybot}" stroke="#bfb8a0" stroke-width="6" opacity="0.5"/>')
    out.append(f'<line x1="{vx+5}" y1="{vy}" x2="{r-60}" y2="{ybot}" stroke="#bfb8a0" stroke-width="6" opacity="0.5"/>')
    # dashed centre line
    for k in range(10):
        t0 = (k / 10) ** 2; t1 = ((k + 0.45) / 10) ** 2
        ya, yb = vy + (ybot - vy) * t0, vy + (ybot - vy) * t1
        wa, wb = 1 + 14 * t0, 1 + 14 * t1
        xa, xb = vx + (960 - vx) * t0, vx + (960 - vx) * t1
        out.append(f'<polygon points="{xa-wa:.0f},{ya:.0f} {xa+wa:.0f},{ya:.0f} {xb+wb:.0f},{yb:.0f} {xb-wb:.0f},{yb:.0f}" fill="#d9a53a" opacity="0.8"/>')
    return "".join(out)


def scrub(y0, n, color):
    return "".join(f'<ellipse cx="{rnd.randint(0, W)}" cy="{y0 + rnd.randint(-20, 60)}" rx="{rnd.randint(14, 40)}" ry="{rnd.randint(8, 18)}" fill="{color}"/>' for _ in range(n))


def semi(x, base, s=1.0, color="#07070b", lights=True, cab_glow=False):
    """Semi truck seen from the side, cab facing right. x = rear of trailer."""
    def S(v): return f"{v*s:.0f}"
    out = [f'<g transform="translate({x} {base}) scale({s})" fill="{color}">',
           '<rect x="0" y="-330" width="620" height="270" rx="6"/>',
           '<rect x="620" y="-120" width="40" height="40"/>',
           '<path d="M650 -60 L650 -250 L760 -250 L800 -190 L850 -175 L860 -60 Z"/>',
           '<rect x="660" y="-300" width="16" height="60"/>',
           '<rect x="664" y="-340" width="8" height="50"/>',
           '</g>']
    # windows and wheels
    out.append(f'<g transform="translate({x} {base}) scale({s})">'
               '<path d="M720 -236 L758 -236 L790 -192 L720 -192 Z" fill="#1d2233"/>'
               + "".join(f'<circle cx="{cx}" cy="-40" r="42" fill="#050508"/><circle cx="{cx}" cy="-40" r="16" fill="#26262c"/>' for cx in (70, 170, 520, 700, 800))
               + '</g>')
    if cab_glow:
        out.append(f'<g transform="translate({x} {base}) scale({s})"><path d="M720 -236 L758 -236 L790 -192 L720 -192 Z" fill="#ffb54a" opacity="0.7"/></g>')
    if lights:
        out.append(f'<g transform="translate({x} {base}) scale({s})">'
                   '<circle cx="852" cy="-110" r="9" fill="#fff3cf"/>'
                   '<circle cx="852" cy="-110" r="50" fill="#fff3cf" opacity="0.45" filter="url(#blur30)"/>'
                   + "".join(f'<circle cx="{cx}" cy="-334" r="5" fill="#ff8a2a"/>' for cx in (40, 200, 360, 520))
                   + '<circle cx="6" cy="-100" r="7" fill="#ff2a2a"/><circle cx="6" cy="-100" r="30" fill="#ff2a2a" opacity="0.5" filter="url(#blur8)"/>'
                   '</g>')
    return "".join(out)


# S1 - truck stop at dusk, the uncle
s1 = f'''
<rect width="{W}" height="{H}" fill="url(#dusk)"/>
{stars(70, 380, 0.5)}
{glow(1500, 740, 300, "#ff6a3a", 0.25)}
{mesas(760, "#170f1c")}
<rect x="0" y="790" width="{W}" height="290" fill="#0d0a10"/>
<g fill="#08070c">
<rect x="1240" y="560" width="520" height="240"/><polygon points="1220,566 1780,566 1760,530 1240,530"/>
</g>
{lit_window(1290, 620, 120, 80)}{lit_window(1440, 620, 120, 80)}{lit_window(1590, 620, 120, 80)}
<rect x="1360" y="430" width="260" height="70" rx="10" fill="#1a0b0d"/>
<rect x="1370" y="440" width="240" height="50" rx="8" fill="none" stroke="#ff3b3b" stroke-width="5"/>
<text x="1490" y="478" text-anchor="middle" font-family="{SANS}" font-weight="bold" font-size="34" fill="#ff5a4a">DINER</text>
{glow(1490, 465, 140, "#ff3b3b", 0.35)}
<rect x="1480" y="500" width="10" height="30" fill="#08070c"/>
{semi(250, 880, 1.0, lights=True)}
<g fill="#040306">
<ellipse cx="1170" cy="630" rx="34" ry="40"/>
<path d="M1120 615 Q1170 570 1220 615 L1232 622 L1108 622 Z"/>
<rect x="1098" y="618" width="146" height="10" rx="4"/>
<path d="M1100 880 L1110 720 C1100 680 1120 668 1170 666 C1220 668 1240 680 1230 720 L1240 880 Z"/>
<path d="M1112 690 L1070 800" stroke="#040306" stroke-width="26" stroke-linecap="round"/>
<path d="M1228 690 L1250 790" stroke="#040306" stroke-width="26" stroke-linecap="round"/>
</g>
<circle cx="1068" cy="806" r="5" fill="#ff8a3a"/>{glow(1068, 806, 18, "#ff8a3a", 0.8)}
<path d="M1068 800 C1060 760 1080 730 1066 690" stroke="#9aa0b5" stroke-width="5" fill="none" opacity="0.25" filter="url(#blur4)"/>
<rect x="0" y="880" width="{W}" height="200" fill="#09080c"/>
{fog(900, "#c08a7a", 0.10)}
'''
save("s1", svg(s1, DEFS))

# S2 - empty desert highway at night, mile 40
s2 = f'''
<rect width="{W}" height="{H}" fill="url(#dsk)"/>
{stars(220, 520, 0.8)}
{moon(560, 210, 70)}
{mesas(560, "#120f1d")}
<rect x="0" y="590" width="{W}" height="490" fill="#14111a"/>
{scrub(620, 60, "#0b0a10")}
{road(960, 572)}
<polygon points="300,1080 1620,1080 1100,700 820,700" fill="url(#beamG)"/>
{marker(1260, 520, 120, 40)}
{glow(1320, 610, 120, "#fff3cf", 0.18)}
{fog(620, "#8a7fa8", 0.12, 80)}
'''
save("s2", svg(s2, DEFS))


# S3 / S3b - close on the marker in headlights
def close_marker(num, ominous=False):
    return f'''
<rect width="{W}" height="{H}" fill="url(#dsk)"/>
{stars(160, 460, 0.7)}
{mesas(600, "#100d18")}
<rect x="0" y="640" width="{W}" height="440" fill="#120f17"/>
<polygon points="0,1080 700,1080 960,640 900,640" fill="url(#road)"/>
<line x1="900" y1="640" x2="120" y2="1080" stroke="#bfb8a0" stroke-width="8" opacity="0.5"/>
{scrub(700, 50, "#0a090e")}
{glow(990, 560, 330, "#fff3cf", 0.20)}
{marker(860, 250, 260, num)}
<ellipse cx="990" cy="960" rx="160" ry="22" fill="#000" opacity="0.5"/>
{glow(990, 920, 260, "#fff3cf", 0.10)}
{'<rect width="1920" height="1080" fill="#3a0a0a" opacity="0.25"/>' if ominous else ''}
{fog(900, "#aab3c8", 0.10)}
'''


save("s3", svg(close_marker(39), DEFS))
save("s3b", svg(close_marker(37, True), DEFS))

# S4 - inside the cab, POV through windshield
s4 = f'''
<rect width="{W}" height="{H}" fill="url(#dsk)"/>
{stars(160, 500, 0.7)}
{mesas(520, "#100d18")}
<rect x="0" y="550" width="{W}" height="530" fill="#120f17"/>
{road(960, 532, 1700)}
<polygon points="400,1080 1520,1080 1060,620 860,620" fill="url(#beamG)"/>
{marker(1130, 500, 46, 22)}
<path d="M0 0 L1920 0 L1920 1080 L0 1080 Z M260 160 L1660 160 L1760 760 L160 760 Z" fill="#060509" fill-rule="evenodd"/>
<rect x="900" y="160" width="120" height="40" fill="#060509"/>
<rect x="0" y="740" width="{W}" height="340" fill="url(#dash)"/>
<path d="M160 760 L1760 760 L1800 800 L120 800 Z" fill="#17141c"/>
<g fill="none" stroke="#08070b" stroke-width="44">
<circle cx="700" cy="1020" r="240"/>
</g>
<path d="M470 1000 L930 1000" stroke="#08070b" stroke-width="34"/>
<circle cx="700" cy="1010" r="56" fill="#0d0b11"/>
<g>
<circle cx="1160" cy="870" r="46" fill="#0b0a0e" stroke="#2c2a33" stroke-width="5"/>
<circle cx="1290" cy="870" r="46" fill="#0b0a0e" stroke="#2c2a33" stroke-width="5"/>
<line x1="1160" y1="870" x2="1186" y2="842" stroke="#ff8a3a" stroke-width="4"/>
<line x1="1290" y1="870" x2="1268" y2="890" stroke="#ff8a3a" stroke-width="4"/>
{glow(1225, 870, 110, "#ff8a3a", 0.12)}
</g>
<rect x="1080" y="150" width="190" height="56" rx="8" fill="#0b0a0e"/>
<rect x="1094" y="160" width="162" height="36" rx="5" fill="#1a1f2d"/>
'''
save("s4", svg(s4, DEFS))

# S5 - the radio clicks on: static and breathing
bars = "".join(f'<rect x="{x}" y="{470 - rnd.randint(10, 90)}" width="10" height="{rnd.randint(10, 90)}" fill="#ff4a3a" opacity="0.8"/>' for x in range(760, 1160, 16))
noise = "".join(f'<rect x="{rnd.randint(620, 1300)}" y="{rnd.randint(300, 760)}" width="{rnd.randint(4, 40)}" height="2" fill="#e8e0ff" opacity="{rnd.uniform(0.05, 0.25):.2f}"/>' for _ in range(160))
s5 = f'''
<rect width="{W}" height="{H}" fill="#07060a"/>
<rect x="0" y="0" width="{W}" height="300" fill="#0c0b10"/>
<rect x="520" y="300" width="880" height="420" rx="30" fill="#141219"/>
<rect x="540" y="320" width="840" height="380" rx="22" fill="#0c0b10" stroke="#2a2731" stroke-width="4"/>
<rect x="720" y="360" width="480" height="140" rx="10" fill="#1a0707"/>
{glow(960, 430, 260, "#ff3b2f", 0.35)}
<text x="1140" y="404" text-anchor="end" font-family="{MONO}" font-size="34" fill="#ff6a5a">FM</text>
{bars}
<g>
<circle cx="680" cy="600" r="64" fill="#1d1a22" stroke="#34303c" stroke-width="5"/>
<line x1="680" y1="600" x2="710" y2="552" stroke="#8a8494" stroke-width="7" stroke-linecap="round"/>
<circle cx="1240" cy="600" r="64" fill="#1d1a22" stroke="#34303c" stroke-width="5"/>
<line x1="1240" y1="600" x2="1200" y2="560" stroke="#8a8494" stroke-width="7" stroke-linecap="round"/>
</g>
{''.join(f'<rect x="{x}" y="560" width="70" height="60" rx="8" fill="#1d1a22" stroke="#34303c" stroke-width="3"/>' for x in (800, 885, 970, 1055))}
<circle cx="1360" cy="340" r="7" fill="#ff3b2f"/>{glow(1360, 340, 22, "#ff3b2f", 0.8)}
{noise}
<g stroke="#ff6a5a" fill="none" opacity="0.55" stroke-width="4">
<path d="M1420 430 Q1460 510 1420 590"/><path d="M1470 400 Q1530 510 1470 620"/><path d="M1520 370 Q1600 510 1520 650"/>
</g>
<rect x="0" y="720" width="{W}" height="360" fill="url(#dash)"/>
'''
save("s5", svg(s5, DEFS))

# S6 - unmarked gravel ramp dropping into the dark
gravel = "".join(f'<circle cx="{rnd.randint(980, 1700)}" cy="{rnd.randint(700, 1080)}" r="{rnd.choice([2, 3, 4])}" fill="#6a6370" opacity="{rnd.uniform(0.2, 0.5):.2f}"/>' for _ in range(260))
s6 = f'''
<rect width="{W}" height="{H}" fill="url(#dsk)"/>
{stars(200, 500, 0.7)}
{mesas(560, "#0e0c16")}
<rect x="0" y="590" width="{W}" height="490" fill="#100e15"/>
<polygon points="930,600 960,600 760,1080 -200,1080" fill="url(#road)"/>
<line x1="958" y1="600" x2="740" y2="1080" stroke="#bfb8a0" stroke-width="6" opacity="0.5"/>
<path d="M960 1080 C1020 900 1080 780 1240 700 C1320 660 1420 650 1500 660 L1540 680 C1420 690 1320 720 1250 780 C1160 860 1120 960 1140 1080 Z" fill="#2a2630"/>
{gravel}
<path d="M1500 660 C1560 668 1620 690 1700 740" stroke="#000" stroke-width="80" opacity="0.6" filter="url(#blur30)"/>
<rect x="1196" y="560" width="14" height="190" fill="#2a2d33"/>
<rect x="1150" y="530" width="106" height="60" fill="#14161b" stroke="#2a2d33" stroke-width="4"/>
<polygon points="200,1080 1500,1080 1180,700 950,700" fill="url(#beamG)" opacity="0.8"/>
{glow(1600, 690, 220, "#000", 0.7)}
{scrub(640, 60, "#08070b")}
{fog(700, "#8a7fa8", 0.12, 90)}
'''
save("s6", svg(s6, DEFS))

# S7 - home at sunrise, truck in the driveway
s7 = f'''
<rect width="{W}" height="{H}" fill="url(#dawn)"/>
{stars(50, 300, 0.4)}
{glow(1500, 760, 360, "#c26a4a", 0.25)}
<path d="M0 780 C400 760 900 770 1300 760 C1600 752 1800 770 1920 760 L1920 1080 L0 1080Z" fill="#0f0e16"/>
<g fill="#07070b">
<polygon points="640,800 640,560 860,430 1080,560 1080,800"/>
<rect x="960" y="450" width="36" height="80"/>
<rect x="580" y="790" width="560" height="16"/>
</g>
{lit_window(700, 600, 80, 90)}
<rect x="900" y="640" width="70" height="160" fill="#140f0e"/>
<circle cx="958" cy="724" r="5" fill="#a7853f"/>
<rect x="895" y="635" width="80" height="6" fill="#ffb54a" opacity="0.4"/>
{dead_tree(450, 800, 360, "#07070b")}
<path d="M1000 1080 L1100 806 L1300 806 L1500 1080 Z" fill="#17151d"/>
{semi(1000, 900, 0.72, lights=False)}
{grass(860, 160, "#0c0b12")}
{fog(840, "#aab3c8", 0.12)}
'''
save("s7", svg(s7, DEFS))

# S8 - the truck found at mile marker zero, something at the wheel
s8 = f'''
<rect width="{W}" height="{H}" fill="url(#dsk)"/>
{stars(200, 480, 0.8)}
{mesas(570, "#110e1b")}
<rect x="0" y="600" width="{W}" height="480" fill="#121017"/>
<polygon points="0,880 1920,820 1920,1080 0,1080" fill="url(#road)"/>
<line x1="0" y1="900" x2="1920" y2="840" stroke="#bfb8a0" stroke-width="6" opacity="0.4"/>
{scrub(660, 50, "#0a090e")}
{semi(300, 880, 1.0, lights=True, cab_glow=False)}
<path d="M1152 702 L1190 870 L1600 870 L1600 760 Z" fill="#fff3cf" opacity="0.10" filter="url(#blur14)"/>
<g transform="translate(300 880)">
<path d="M720 -236 L758 -236 L790 -192 L720 -192 Z" fill="#20283d"/>
<ellipse cx="742" cy="-214" rx="13" ry="16" fill="#030305"/>
<path d="M724 -192 Q742 -206 762 -192 Z" fill="#030305"/>
</g>
{eyes(1042, 668, 12, 2.6)}
{marker(1420, 560, 110, 0)}
{glow(1475, 650, 140, "#fff3cf", 0.15)}
{fog(880, "#aab3c8", 0.12)}
'''
save("s8", svg(s8, DEFS))

# S9 - the trooper at the door, someone in the doorway
s9 = f'''
<rect width="{W}" height="{H}" fill="url(#dawn)"/>
<rect x="0" y="0" width="{W}" height="{H}" fill="#0a0910"/>
<rect x="560" y="120" width="800" height="900" fill="#100d12"/>
<rect x="760" y="220" width="400" height="720" fill="#ffb54a" opacity="0.85"/>
<rect x="760" y="220" width="400" height="720" fill="#ffb54a" filter="url(#blur30)" opacity="0.6"/>
<rect x="740" y="200" width="440" height="20" fill="#08070b"/>
<rect x="740" y="200" width="20" height="740" fill="#08070b"/><rect x="1160" y="200" width="20" height="740" fill="#08070b"/>
<polygon points="1160,220 1250,180 1250,980 1160,940" fill="#1a110c"/>
{figure(960, 940, 600, "#0b0606")}
{eyes(960, 418, 26, 5.5)}
<polygon points="560,1080 1360,1080 1180,940 740,940" fill="#ffb54a" opacity="0.18"/>
<g transform="translate(300 0)"><g fill="#030304">
<path d="M80 1080 L110 760 C100 700 160 670 260 666 C360 670 420 700 410 760 L440 1080 Z"/>
<ellipse cx="260" cy="610" rx="66" ry="74"/>
<path d="M150 590 Q260 500 370 590 L390 600 L130 600 Z"/>
<rect x="120" y="594" width="280" height="16" rx="6"/>
<path d="M400 760 L560 800" stroke="#030304" stroke-width="40" stroke-linecap="round"/>
</g>
<polygon points="560,800 860,700 900,900 560,812" fill="#fff6d8" opacity="0.12"/>
<circle cx="560" cy="802" r="14" fill="#fff6d8"/>{glow(560, 802, 40, "#fff6d8", 0.6)}</g>
{glow(1330, 140, 160, "#2a4aff", 0.25)}{glow(560, 160, 140, "#ff2a2a", 0.22)}
'''
save("s9", svg(s9, DEFS))
