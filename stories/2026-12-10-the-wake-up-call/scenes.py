"""Scenes for The Wake-Up Call (1920x1080 SVG each)."""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *

def snow(n, ymax=1080, op=0.8, seed=3):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.randint(0, W)}" cy="{r.randint(0, ymax)}" r="{r.choice([1.5, 2, 2.5, 3.5])}" '
                   f'fill="#e8edf7" opacity="{r.uniform(0.25, op):.2f}"/>' for _ in range(n))

NIGHT = sky("nsky", "#05060d", "#0f1324", "#1b2033")

# ---------- S1: motel office in the storm ----------
save("s1", svg(f'''
<rect width="{W}" height="{H}" fill="url(#nsky)"/>
{fog(520, "#8090b0", 0.12, 160)}
<path d="M0 820 C400 800 900 815 1300 805 C1600 800 1800 812 1920 808 L1920 1080 L0 1080Z" fill="#c9d1e0" opacity="0.18"/>
<path d="M0 835 C500 828 1000 838 1920 828 L1920 1080 L0 1080Z" fill="#141826"/>
<!-- office building -->
<rect x="560" y="520" width="760" height="310" fill="#0b0c14"/>
<polygon points="530,525 1410,525 1380,480 560,480" fill="#07080e"/>
<path d="M530 525 Q970 505 1410 525" stroke="#d7deea" stroke-width="10" fill="none" opacity="0.5"/>
{lit_window(640, 590, 420, 170, "#f2b45a")}
<!-- clerk silhouette at counter -->
<g fill="#120a06">
<ellipse cx="900" cy="640" rx="26" ry="32"/>
<path d="M850 760 L858 690 Q900 668 942 690 L950 760Z"/>
<rect x="640" y="715" width="420" height="45" fill="#2a1a0e"/>
</g>
<rect x="1100" y="600" width="140" height="230" fill="#1a1620"/>
<rect x="1112" y="612" width="116" height="110" fill="#e9b35e" opacity="0.55"/>
<circle cx="1215" cy="730" r="6" fill="#b58a3c"/>
<!-- neon sign -->
<rect x="1290" y="300" width="16" height="540" fill="#07080e"/>
<rect x="1160" y="240" width="270" height="110" rx="10" fill="#0c0b12" stroke="#2b1418" stroke-width="5"/>
<text x="1295" y="318" text-anchor="middle" font-family="{SANS}" font-weight="700" font-size="64" fill="#ff3b3b" letter-spacing="6">MOTEL</text>
{glow(1295, 295, 150, "#ff2a2a", 0.25)}
<rect x="1185" y="365" width="220" height="56" fill="#0c0b12"/>
<text x="1295" y="404" text-anchor="middle" font-family="{SANS}" font-weight="700" font-size="30" fill="#ffb54a" letter-spacing="4">VACANCY</text>
{glow(960, 680, 260, "#f2b45a", 0.18)}
<path d="M640 830 L520 1080 L1100 1080 L1060 830Z" fill="#f2b45a" opacity="0.07"/>
{snow(260)}
''', NIGHT))

# ---------- S2: last room on the row ----------
doors = ""
for i, x in enumerate([300, 520, 740, 960 - 70]):
    pass
row = ""
for i, x in enumerate([180, 420, 660]):
    num = 11 + i
    row += f'<rect x="{x}" y="560" width="110" height="230" fill="#14121c" stroke="#24202e" stroke-width="5"/>'
    row += f'<text x="{x + 55}" y="600" text-anchor="middle" font-family="{SANS}" font-size="26" fill="#55506a">{num}</text>'
    row += f'<rect x="{x + 130}" y="590" width="80" height="90" fill="#0d0c14"/>'
save("s2", svg(f'''
<rect width="{W}" height="{H}" fill="url(#nsky)"/>
{stars(60, 300, 0.4)}
{fog(470, "#8090b0", 0.1, 150)}
<rect x="0" y="480" width="1380" height="350" fill="#0b0c14"/>
<polygon points="0,490 1400,490 1380,450 0,450" fill="#07080e"/>
<path d="M0 488 Q700 472 1400 488" stroke="#d7deea" stroke-width="10" fill="none" opacity="0.45"/>
{row}
<!-- room 14 -->
<rect x="900" y="560" width="120" height="240" fill="#1d1824" stroke="#3a2a22" stroke-width="6"/>
<rect x="938" y="596" width="44" height="34" fill="#c9a24e"/>
<text x="960" y="622" text-anchor="middle" font-family="{SANS}" font-weight="700" font-size="26" fill="#1a1208">14</text>
<circle cx="1004" cy="700" r="6" fill="#b58a3c"/>
<rect x="1060" y="585" width="150" height="110" fill="#0d0c14"/>
<rect x="1068" y="593" width="134" height="94" fill="#26202e"/>
<path d="M1068 593 L1100 687 M1202 593 L1170 687" stroke="#14121a" stroke-width="10"/>
<!-- porch light -->
<rect x="950" y="525" width="20" height="18" fill="#ffd38a"/>
{glow(960, 540, 120, "#ffc06a", 0.55)}
<path d="M960 540 L850 820 L1080 820Z" fill="#ffc06a" opacity="0.1"/>
<!-- snowy lot and car -->
<path d="M0 830 C500 818 1000 830 1920 820 L1920 1080 L0 1080Z" fill="#1a1f2e"/>
<path d="M0 830 C500 818 1000 830 1920 820 L1920 860 L0 870Z" fill="#c9d1e0" opacity="0.2"/>
<g fill="#06070c">
<path d="M640 960 L660 900 Q690 860 760 852 L900 850 Q960 852 990 900 L1020 905 Q1050 915 1050 960Z"/>
<circle cx="720" cy="965" r="30"/><circle cx="980" cy="965" r="30"/>
</g>
<path d="M670 898 Q700 852 770 846 L900 844 Q955 846 985 898" stroke="#dfe5ef" stroke-width="14" fill="none" opacity="0.55"/>
<!-- highway and sign far right -->
<rect x="1500" y="360" width="12" height="470" fill="#07080e"/>
<rect x="1430" y="330" width="160" height="70" fill="#0d1a12"/>
{snow(300, seed=5)}
''', NIGHT))

# ---------- shared room interior ----------
def room(clock="3:00", ring=False, sleeper=False, dawn=0.0, extra="", zc=(960, 540), z=1.0):
    win_col = "#3b4a6e" if dawn == 0 else "#8d96a8"
    rings = ""
    if ring:
        rings = "".join(f'<path d="M{1150 - k * 22} {555 - k * 22} Q{1210} {520 - k * 34} {1270 + k * 22} {555 - k * 22}" stroke="#e8edf7" stroke-width="5" fill="none" opacity="{0.7 - k * 0.18:.2f}"/>' for k in range(3))
    head = ""
    if sleeper:
        head = '''<ellipse cx="700" cy="640" rx="70" ry="52" fill="#1d1510"/>
<path d="M640 650 Q700 610 770 640" stroke="#0c0806" stroke-width="16" fill="none"/>
<g fill="#e8e2d2"><ellipse cx="680" cy="664" rx="12" ry="7"/><ellipse cx="722" cy="664" rx="12" ry="7"/></g>
<g fill="#050304"><circle cx="684" cy="664" r="5"/><circle cx="726" cy="664" r="5"/></g>'''
    return svg(f'''
<rect width="{W}" height="{H}" fill="#0a0b12"/>
<g transform="translate(960,560) scale({z}) translate({-zc[0]},{-zc[1]})">
<rect x="-400" y="-400" width="2800" height="1160" fill="#11121c"/>
<!-- wallpaper stripes -->
{''.join(f'<rect x="{x}" y="-400" width="30" height="1160" fill="#141522"/>' for x in range(-360, 2400, 90))}
<!-- window with curtains -->
<rect x="1400" y="150" width="380" height="360" fill="{win_col}"/>
<rect x="1400" y="150" width="380" height="360" fill="{win_col}" filter="url(#blur30)" opacity="{0.4 + dawn * 0.6:.2f}"/>
{snow(40, 500, 0.6, 9).replace('<circle', '<circle clip-path="url(#wclip)"')}
<path d="M1380 140 Q1450 330 1420 530 L1380 530Z" fill="#2a1418"/>
<path d="M1800 140 Q1730 330 1760 530 L1800 530Z" fill="#2a1418"/>
<path d="M1400 520 L1100 1080 L1900 1080 L1780 520Z" fill="{win_col}" opacity="{0.05 + dawn * 0.12:.2f}"/>
<!-- bed -->
<rect x="420" y="560" width="70" height="200" fill="#1a1210"/>
<rect x="480" y="640" width="660" height="150" fill="#2b2230"/>
<path d="M480 660 Q600 600 760 640 Q900 610 1140 650 L1140 800 L480 800Z" fill="#3a2f44"/>
<ellipse cx="560" cy="635" rx="85" ry="34" fill="#cfc8bc" opacity="0.8"/>
{head}
{'<path d="M600 800 L600 700 Q700 694 800 664 Q960 620 1060 650 L1140 660 L1140 800Z" fill="#4a3c57"/><path d="M600 700 Q700 694 800 664" stroke="#5c4c6a" stroke-width="8" fill="none"/>' if sleeper else ''}
<rect x="480" y="790" width="660" height="40" fill="#120d10"/>
<!-- nightstand, lamp off, phone, clock -->
<rect x="1150" y="610" width="200" height="190" fill="#1d1512"/>
<rect x="1150" y="610" width="200" height="16" fill="#2a1f19"/>
<rect x="1170" y="660" width="160" height="12" fill="#120c0a"/>
<!-- phone -->
<path d="M1170 610 L1185 575 L1265 575 L1280 610Z" fill="#c9c2b2"/>
<path d="M1160 572 Q1225 540 1290 572 L1282 584 Q1225 560 1168 584Z" fill="#d8d1c1"/>
<rect x="1205" y="584" width="40" height="18" rx="3" fill="#8a2020"/>
{rings}
<!-- clock -->
<rect x="1292" y="578" width="56" height="32" rx="4" fill="#0b0a0c"/>
<text x="1320" y="603" text-anchor="middle" font-family="{MONO}" font-weight="700" font-size="22" fill="#ff2e2e">{clock}</text>
{glow(1320, 594, 60, "#ff2020", 0.5)}
{glow(1225, 590, 140, "#ff3030", 0.08 if ring else 0.0)}
<!-- carpet -->
<rect x="-400" y="830" width="2800" height="800" fill="#120b0d"/>
</g>
{extra}
''', f'{sky("x","#000","#000","#000")}<clipPath id="wclip"><rect x="1400" y="150" width="380" height="360"/></clipPath>')

save("s3", room(clock="3:00", ring=True, zc=(1180, 610), z=1.7))
save("s4", room(clock="3:04", sleeper=True, zc=(950, 640), z=1.3))

# ---------- S5: phone close-up, 3:30 ----------
save("s5", svg(f'''
<rect width="{W}" height="{H}" fill="#08080d"/>
{glow(960, 560, 420, "#ff2a2a", 0.08)}
<rect x="300" y="700" width="1320" height="380" fill="#1d1512"/>
<rect x="300" y="700" width="1320" height="30" fill="#2a1f19"/>
<!-- phone body -->
<path d="M640 720 L700 520 L1140 520 L1200 720Z" fill="#bdb6a6"/>
<path d="M660 715 L712 540 L1128 540 L1180 715Z" fill="#cfc8b8"/>
<!-- keypad -->
{''.join(f'<rect x="{830 + c * 64}" y="{590 + r * 34}" width="48" height="24" rx="5" fill="#ece6d8" stroke="#8a8476" stroke-width="2"/>' for r in range(3) for c in range(3))}
<!-- handset -->
<path d="M600 470 Q920 380 1240 470 L1225 520 Q1140 490 1120 520 L720 520 Q700 490 615 520Z" fill="#ddd6c6"/>
<ellipse cx="660" cy="495" rx="70" ry="38" fill="#cbc4b4"/>
<ellipse cx="1180" cy="495" rx="70" ry="38" fill="#cbc4b4"/>
<!-- message light -->
<circle cx="740" cy="650" r="16" fill="#ff2a2a"/>
{glow(740, 650, 60, "#ff2a2a", 0.7)}
<!-- ring lines -->
{''.join(f'<path d="M{560 - k * 50} {440 - k * 40} Q{920} {330 - k * 70} {1280 + k * 50} {440 - k * 40}" stroke="#f0f2f8" stroke-width="7" fill="none" opacity="{0.75 - k * 0.2:.2f}"/>' for k in range(3))}
<!-- clock -->
<rect x="1175" y="590" width="205" height="105" rx="10" fill="#0b0a0c" stroke="#1e1a1c" stroke-width="4"/>
<text x="1277" y="664" text-anchor="middle" font-family="{MONO}" font-weight="700" font-size="62" fill="#ff2e2e">3:30</text>
{glow(1277, 642, 110, "#ff2020", 0.45)}
'''))

# ---------- S6: bare feet circling the bed ----------
legs = '''<g fill="#9a978e">
<path d="M890 420 L905 780 Q900 830 880 845 L850 860 Q842 872 870 872 L930 868 Q945 860 940 830 L935 780 L930 420Z"/>
<path d="M1010 420 L1020 770 Q1030 820 1050 840 L1090 858 Q1098 872 1070 872 L1010 868 Q995 860 995 830 L985 780 L970 420Z"/>
</g>
<g fill="#5e5c56" opacity="0.7"><path d="M905 420 L918 780 L930 420Z"/><path d="M985 420 L998 780 L1010 420Z"/></g>'''
save("s6", svg(f'''
<rect width="{W}" height="{H}" fill="#08080d"/>
<rect x="0" y="0" width="{W}" height="700" fill="#0e0f17"/>
<!-- bathroom door ajar with light strip -->
<rect x="1220" y="120" width="300" height="600" fill="#151520"/>
<rect x="1230" y="130" width="30" height="580" fill="#e9eef6"/>
{glow(1245, 420, 120, "#dfe8ff", 0.5)}
<path d="M1230 710 L1120 1080 L1400 1080 L1260 710Z" fill="#dfe8ff" opacity="0.12"/>
<rect x="1260" y="130" width="250" height="580" fill="#181722"/>
<!-- tall darkness of the figure, legs emerging below -->
<rect x="0" y="700" width="{W}" height="380" fill="#130c0e"/>
<path d="M860 0 L1060 0 L1050 430 L870 430Z" fill="#040306"/>
<ellipse cx="960" cy="420" rx="150" ry="90" fill="#040306" filter="url(#blur30)"/>
{legs}
<ellipse cx="960" cy="875" rx="170" ry="16" fill="#000" opacity="0.6"/>
<!-- wet footprints trail toward the bathroom -->
{''.join(f'<ellipse cx="{x}" cy="{y}" rx="22" ry="11" fill="#6f7d96" opacity="0.35"/>' for x, y in [(1140, 900), (1200, 960), (1180, 1020), (760, 930), (680, 1000)])}
<!-- bed edge in foreground -->
<path d="M0 760 L520 740 Q560 900 540 1080 L0 1080Z" fill="#2b2230"/>
<path d="M0 760 L520 740 L530 790 L0 815Z" fill="#43364f"/>
'''))

# ---------- S7: dawn at the window ----------
save("s7", room(clock="6:58", sleeper=True, dawn=1.0, zc=(1480, 470), z=1.35))

# ---------- S8: the bill at the front desk ----------
save("s8", svg(f'''
<rect width="{W}" height="{H}" fill="#0f0c0a"/>
<rect x="0" y="0" width="{W}" height="600" fill="#17120f"/>
<!-- key board with hooks, 14 missing -->
<rect x="1250" y="120" width="420" height="330" fill="#2a1d14" stroke="#3d2a1c" stroke-width="6"/>
{''.join(f'<circle cx="{1300 + c * 90}" cy="{170 + r * 90}" r="5" fill="#9a7a3c"/><path d="M{1300 + c * 90} {170 + r * 90} l0 30" stroke="#b9974f" stroke-width="5"/><rect x="{1288 + c * 90}" y="{200 + r * 90}" width="24" height="34" rx="4" fill="#8a2a22"/>' for r in range(3) for c in range(4) if (r, c) != (1, 2))}
<circle cx="1480" cy="260" r="5" fill="#9a7a3c"/>
<text x="1480" y="315" text-anchor="middle" font-family="{SANS}" font-size="22" fill="#a08a66">14</text>
<!-- counter -->
<rect x="0" y="600" width="{W}" height="480" fill="#24170f"/>
<rect x="0" y="600" width="{W}" height="26" fill="#3a2718"/>
<!-- bell -->
<path d="M560 600 Q560 540 610 540 Q660 540 660 600Z" fill="#b9974f"/>
<rect x="545" y="596" width="130" height="10" fill="#7a5f2c"/><circle cx="610" cy="534" r="7" fill="#d1b06a"/>
<!-- receipt printer + bill -->
<rect x="780" y="540" width="360" height="90" rx="10" fill="#1a1a1e"/>
<path d="M800 560 L1120 560 L1150 1040 L770 1040Z" fill="#ebe5d6"/>
<g font-family="{MONO}" font-size="30" fill="#2a2520">
<text x="960" y="640" text-anchor="middle" font-weight="700">ROOM 14</text>
<text x="820" y="710">1 NIGHT</text><text x="1100" y="710" text-anchor="end">$49</text>
<text x="820" y="770" font-weight="700" fill="#9a1414">WAKE-UP CALL</text>
<text x="820" y="815" fill="#9a1414">3:00 AM</text>
<text x="820" y="880">REQUESTED</text>
<text x="820" y="925">BY RM 14</text>
<text x="820" y="970">AT 10:47 PM</text>
</g>
{glow(960, 800, 300, "#ffe2b0", 0.08)}
<!-- desk lamp -->
<path d="M260 600 L300 380 L420 380 L460 600Z" fill="#0a0806"/>
{glow(360, 480, 200, "#ffb54a", 0.25)}
'''))

# ---------- S9: room 14 from outside at gray morning ----------
save("s9", svg(f'''
<rect width="{W}" height="{H}" fill="url(#msky)"/>
{fog(520, "#b9c0cc", 0.18, 180)}
<rect x="0" y="380" width="{W}" height="470" fill="#1a1c24"/>
<polygon points="0,390 1920,390 1920,340 0,340" fill="#12131a"/>
<path d="M0 388 Q960 372 1920 388" stroke="#e3e8f0" stroke-width="12" fill="none" opacity="0.6"/>
<!-- door 14 -->
<rect x="560" y="470" width="150" height="330" fill="#2a2430" stroke="#3a2a22" stroke-width="6"/>
<rect x="608" y="512" width="54" height="40" fill="#c9a24e"/>
<text x="635" y="542" text-anchor="middle" font-family="{SANS}" font-weight="700" font-size="30" fill="#1a1208">14</text>
<circle cx="690" cy="650" r="7" fill="#b58a3c"/>
<!-- window, curtain parted a crack -->
<rect x="820" y="490" width="420" height="200" fill="#0a0a0e" stroke="#2b2a30" stroke-width="8"/>
<rect x="828" y="498" width="196" height="184" fill="#4a3a40"/>
<rect x="1060" y="498" width="172" height="184" fill="#4a3a40"/>
<path d="M828 498 l0 184 M870 498 l0 184 M920 498 l0 184 M970 498 l0 184 M1100 498 l0 184 M1150 498 l0 184 M1200 498 l0 184" stroke="#3a2c32" stroke-width="6"/>
<rect x="1024" y="498" width="36" height="184" fill="#030304"/>
<ellipse cx="1042" cy="562" rx="18" ry="30" fill="#b8b4aa" opacity="0.85"/>
<g fill="#050304"><circle cx="1036" cy="554" r="3.5"/><circle cx="1049" cy="554" r="3.5"/></g>
<path d="M1033 574 Q1042 578 1051 574" stroke="#050304" stroke-width="2" fill="none"/>
<!-- snow and empty lot -->
<path d="M0 840 C600 828 1300 845 1920 832 L1920 1080 L0 1080Z" fill="#c9d0dc" opacity="0.55"/>
<path d="M0 860 C600 850 1300 862 1920 852 L1920 1080 L0 1080Z" fill="#8e96a6"/>
<!-- my footprints leaving -->
{''.join(f'<ellipse cx="{640 + i * 18}" cy="{870 + i * 30}" rx="16" ry="8" fill="#5b6272" opacity="0.6"/>' for i in range(7))}
{snow(150, seed=11, op=0.6)}
''', sky("msky", "#5a6170", "#7d8494", "#9aa1ae")))
