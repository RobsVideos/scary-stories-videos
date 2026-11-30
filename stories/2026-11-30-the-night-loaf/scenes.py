"""Scenes for The Night Loaf."""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *


def snow(n, op=0.8, x0=0, x1=W, y0=0, y1=H, r=(1.5, 4.5), streak=0):
    out = []
    for _ in range(n):
        x = rnd.randint(x0, x1); y = rnd.randint(y0, y1); rr = rnd.uniform(*r)
        if streak:
            out.append(f'<line x1="{x}" y1="{y}" x2="{x - streak}" y2="{y + streak * 0.6:.0f}" stroke="#e6ecf7" stroke-width="{rr * .8:.1f}" stroke-linecap="round" opacity="{rnd.uniform(0.25, op):.2f}"/>')
        else:
            out.append(f'<circle cx="{x}" cy="{y}" r="{rr:.1f}" fill="#eef2fb" opacity="{rnd.uniform(0.3, op):.2f}"/>')
    return "".join(out)


def loaf(cx, cy, s=1.0, warm=True):
    c1, c2 = ("#c07a35", "#8a4f1e") if warm else ("#5a4636", "#3a2c22")
    return (f'<g transform="translate({cx} {cy}) scale({s})">'
            f'<ellipse cx="0" cy="18" rx="120" ry="20" fill="#000" opacity="0.4"/>'
            f'<path d="M-110 15 C-118 -40 -60 -78 0 -78 C60 -78 118 -40 110 15 Z" fill="{c1}"/>'
            f'<path d="M-110 15 C-100 -10 -80 -20 -60 -18 L60 -18 C80 -20 100 -10 110 15 Z" fill="{c2}" opacity="0.6"/>'
            + "".join(f'<path d="M{x} -60 q22 10 34 30" stroke="#e8b36a" stroke-width="7" fill="none" stroke-linecap="round"/>' for x in (-60, -15, 30))
            + '</g>')


def mountains(fill="#121a2c", fill2="#0c1220", snowcap="#5d6a85"):
    return (f'<path d="M0 620 L220 380 L360 500 L560 300 L780 520 L960 360 L1180 540 L1380 330 L1600 520 L1760 400 L1920 560 L1920 1080 L0 1080Z" fill="{fill}"/>'
            f'<g fill="{snowcap}" opacity="0.55"><path d="M560 300 L520 345 L560 335 L600 352Z"/><path d="M1380 330 L1335 380 L1380 368 L1425 385Z"/><path d="M960 360 L925 400 L962 392 L995 405Z"/><path d="M220 380 L190 415 L225 408 L250 418Z"/></g>'
            f'<path d="M0 700 L300 560 L520 660 L760 540 L1000 650 L1260 560 L1500 660 L1760 570 L1920 640 L1920 1080 L0 1080Z" fill="{fill2}"/>')


# S1 — the bakery at the edge of a mountain town, snowing
houses = (f'<g fill="#080a12"><polygon points="180,850 180,700 270,640 360,700 360,850"/><polygon points="1580,850 1580,690 1680,620 1780,690 1780,850"/></g>'
          + lit_window(240, 730, 40, 46, "#e89a45") + lit_window(1650, 720, 44, 50, "#e89a45")
          + '<g fill="#c9d2e4" opacity="0.8"><polygon points="170,702 270,636 370,702 360,708 270,650 180,708"/><polygon points="1570,692 1680,616 1790,692 1780,698 1680,630 1580,698"/></g>')
scenes1 = svg(f'''
<rect width="{W}" height="{H}" fill="url(#sk1)"/>
{stars(90, 380, 0.5)}
{mountains()}
{houses}
<g fill="#06070c">
<polygon points="640,880 640,560 960,400 1280,560 1280,880"/>
<rect x="1110" y="410" width="60" height="120"/>
</g>
<polygon points="620,566 960,392 1300,566 1288,578 960,414 632,578" fill="#d7deec"/>
<rect x="1104" y="400" width="72" height="16" fill="#d7deec"/>
<path d="M1140 395 C1120 340 1170 310 1150 250 C1135 210 1180 180 1165 130" stroke="#8d97ad" stroke-width="26" fill="none" opacity="0.25" filter="url(#blur8)"/>
{lit_window(700, 640, 210, 170, "#ffb54a")}
{lit_window(1010, 640, 210, 170, "#ffb54a")}
<rect x="900" y="660" width="120" height="220" fill="#1a110b"/>
<rect x="912" y="672" width="96" height="80" fill="#ffb54a" opacity="0.85"/>
<circle cx="995" cy="790" r="6" fill="#a7853f"/>
<line x1="960" y1="540" x2="960" y2="560" stroke="#06070c" stroke-width="4"/>
<rect x="850" y="560" width="220" height="56" rx="6" fill="#2a1a10" stroke="#a7853f" stroke-width="3"/>
<text x="960" y="599" text-anchor="middle" font-family="{SERIF}" font-size="32" fill="#e9d6a8" letter-spacing="6">BAKERY</text>
<g opacity="0.55">{loaf(760, 790, 0.35)}{loaf(840, 795, 0.32)}{loaf(1080, 790, 0.35)}{loaf(1160, 795, 0.32)}</g>
<ellipse cx="960" cy="900" rx="420" ry="80" fill="#ffb54a" opacity="0.18" filter="url(#blur60)"/>
<path d="M0 880 C400 860 800 885 1200 875 C1500 868 1700 880 1920 872 L1920 1080 L0 1080Z" fill="#b9c3d8"/>
<path d="M0 930 C500 910 1300 935 1920 915 L1920 1080 L0 1080Z" fill="#8f9ab3"/>
<ellipse cx="960" cy="905" rx="340" ry="40" fill="#ffc77a" opacity="0.35" filter="url(#blur30)"/>
{fog(760, op=0.1)}
{snow(260)}
''', sky("sk1", "#04060e", "#141c33", "#2b3350"))
save("s1", scenes1)

# S2 — the chalked rule inside the flour bin lid
s2 = svg(f'''
<rect width="{W}" height="{H}" fill="#120c08"/>
<rect x="0" y="0" width="{W}" height="700" fill="url(#wall2)"/>
{"".join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="#1d130c" stroke-width="3" opacity="0.6"/>' for y in range(60, 700, 70))}
<rect x="0" y="700" width="{W}" height="380" fill="#2b1b10"/>
<rect x="0" y="700" width="{W}" height="14" fill="#3d2717"/>
<circle cx="960" cy="120" r="300" fill="#ffb54a" opacity="0.18" filter="url(#blur60)"/>
<line x1="960" y1="0" x2="960" y2="90" stroke="#0a0705" stroke-width="5"/>
<path d="M910 120 L1010 120 L985 90 L935 90Z" fill="#1a110b"/>
<ellipse cx="960" cy="124" rx="22" ry="10" fill="#ffd58a"/>
<!-- open lid -->
<polygon points="640,250 1280,250 1300,560 620,560" fill="#4a3020"/>
<polygon points="660,270 1260,270 1276,540 644,540" fill="#20140c"/>
{"".join(f'<line x1="{x}" y1="270" x2="{x + (x - 960) * 0.05:.0f}" y2="540" stroke="#2a1a10" stroke-width="4"/>' for x in range(740, 1260, 90))}
<g font-family="{SERIF}" fill="#e8e4da" opacity="0.88" text-anchor="middle" transform="rotate(-1.5 960 400)">
<text x="960" y="350" font-size="54" letter-spacing="4">ONE LOAF</text>
<text x="960" y="425" font-size="54" letter-spacing="4">ON THE STEP</text>
<text x="960" y="500" font-size="40" letter-spacing="8">NEVER SKIP</text>
</g>
<line x1="800" y1="512" x2="1120" y2="508" stroke="#e8e4da" stroke-width="4" opacity="0.7"/>
<!-- bin -->
<rect x="620" y="560" width="680" height="360" fill="#5a3a24"/>
<rect x="620" y="560" width="680" height="30" fill="#6e4a2e"/>
{"".join(f'<line x1="620" y1="{y}" x2="1300" y2="{y}" stroke="#3e2716" stroke-width="4"/>' for y in (660, 760, 860))}
<ellipse cx="960" cy="575" rx="300" ry="18" fill="#efe9dc"/>
<!-- flour sacks + rolling pin -->
<path d="M250 940 C220 820 260 720 300 690 L420 690 C460 720 500 820 470 940Z" fill="#c9bea6"/>
<path d="M300 690 L320 660 L400 660 L420 690Z" fill="#a89d85"/>
<path d="M1500 950 C1470 830 1510 740 1550 710 L1670 710 C1710 740 1750 830 1720 950Z" fill="#b6ab93"/>
<rect x="1360" y="880" width="300" height="34" rx="17" fill="#9a6b3e" transform="rotate(-8 1510 897)"/>
<ellipse cx="960" cy="1010" rx="500" ry="40" fill="#efe9dc" opacity="0.15" filter="url(#blur30)"/>
''', '<linearGradient id="wall2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2618"/><stop offset="1" stop-color="#22160d"/></linearGradient>')
save("s2", s2)


def back_door(bulb_on=True, with_loaf=True):
    bulb = (f'{glow(960, 250, 220, "#ffc06a", 0.45)}<circle cx="960" cy="250" r="16" fill="#ffe2a8"/>'
            f'<polygon points="960,250 620,1080 1300,1080" fill="#ffc06a" opacity="0.08"/>') if bulb_on else '<circle cx="960" cy="250" r="14" fill="#3a3a40"/>'
    lf = loaf(960, 826, 0.75) + '<path d="M880 770 C900 730 1020 730 1040 770 L1030 800 L890 800Z" fill="#d9d0bf" opacity="0.0"/>' if with_loaf else ''
    return f'''
<rect width="{W}" height="{H}" fill="#0b0f1c"/>
<rect x="0" y="0" width="{W}" height="840" fill="url(#wallB)"/>
{"".join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="#141a2a" stroke-width="3"/>' for y in range(40, 840, 46))}
<rect x="780" y="320" width="360" height="520" fill="#20150e"/>
<rect x="800" y="340" width="320" height="500" fill="#2f2015"/>
<rect x="830" y="380" width="260" height="190" fill="none" stroke="#1d120b" stroke-width="6"/>
<rect x="830" y="600" width="260" height="200" fill="none" stroke="#1d120b" stroke-width="6"/>
<circle cx="1080" cy="590" r="12" fill="#a7853f"/>
<rect x="940" y="236" width="40" height="18" fill="#1a1a1e"/>
{bulb}
<rect x="700" y="830" width="520" height="40" fill="#5c5f6b"/>
<rect x="680" y="866" width="560" height="44" fill="#4a4d58"/>
<path d="M0 900 C400 880 700 905 960 900 C1300 895 1600 885 1920 898 L1920 1080 L0 1080Z" fill="#c5cee0"/>
<path d="M690 870 C800 858 1120 858 1230 870 L1230 880 L690 880Z" fill="#dfe5f0"/>
<path d="M700 832 C800 822 1120 822 1210 832 L1210 840 L700 840Z" fill="#dfe5f0"/>
{lf}
'''

wallB = '<linearGradient id="wallB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#151b2c"/><stop offset="1" stop-color="#1f2638"/></linearGradient>'

# S3 — the loaf on the back step, clean snow, no prints
save("s3", svg(back_door() + snow(90, 0.6) + fog(980, "#dfe6f5", 0.12), wallB))

# S4 — blizzard, power dead, cold oven
s4 = svg(f'''
<rect width="{W}" height="{H}" fill="#070a12"/>
<rect x="0" y="0" width="{W}" height="760" fill="#0c111c"/>
{"".join(f'<rect x="{x}" y="{y}" width="110" height="46" fill="none" stroke="#141a28" stroke-width="3"/>' for x in range(0, W, 120) for y in range(0, 760, 54))}
<!-- window with blizzard -->
<rect x="1240" y="180" width="380" height="380" fill="#3a4766"/>
<rect x="1240" y="180" width="380" height="380" fill="#8fa3cc" opacity="0.25"/>
<g clip-path="url(#win4)">{snow(260, 0.9, 1240, 1620, 160, 580, (1.5, 3.5), streak=40)}</g>
<line x1="1430" y1="180" x2="1430" y2="560" stroke="#06080e" stroke-width="12"/>
<line x1="1240" y1="370" x2="1620" y2="370" stroke="#06080e" stroke-width="12"/>
<rect x="1240" y="180" width="380" height="380" fill="none" stroke="#06080e" stroke-width="16"/>
<path d="M1250 545 C1320 520 1400 530 1440 515 C1500 525 1560 515 1610 540 L1610 552 L1250 552Z" fill="#dde3ef"/>
<polygon points="1240,560 1620,560 1900,1080 900,1080" fill="#8fa3cc" opacity="0.06"/>
<!-- brick oven, cold -->
<path d="M420 760 L420 380 C420 260 560 200 700 200 C840 200 980 260 980 380 L980 760Z" fill="#1d1a1e"/>
{"".join(f'<line x1="420" y1="{y}" x2="980" y2="{y}" stroke="#121014" stroke-width="3"/>' for y in range(300, 760, 40))}
<path d="M560 600 L560 500 C560 440 630 410 700 410 C770 410 840 440 840 500 L840 600Z" fill="#030304"/>
<rect x="540" y="596" width="320" height="22" fill="#2b2a30"/>
<rect x="600" y="160" width="200" height="60" fill="#18151a"/>
<!-- empty racks -->
<g stroke="#2a2d38" stroke-width="6">
<line x1="1050" y1="380" x2="1050" y2="900"/><line x1="1200" y1="380" x2="1200" y2="900"/>
{"".join(f'<line x1="1050" y1="{y}" x2="1200" y2="{y}"/>' for y in (440, 540, 640, 740, 840))}
</g>
<rect x="0" y="760" width="{W}" height="320" fill="#0d0f16"/>
<rect x="300" y="760" width="900" height="30" fill="#1b1d26"/>
<!-- dead bulb -->
<line x1="760" y1="0" x2="760" y2="70" stroke="#05060a" stroke-width="4"/>
<path d="M720 95 L800 95 L780 70 L740 70Z" fill="#0f1016"/><circle cx="760" cy="105" r="14" fill="#2c2e36"/>
{fog(900, "#7d8db0", 0.08)}
''', '<clipPath id="win4"><rect x="1240" y="180" width="380" height="380"/></clipPath>')
save("s4", s4)

# S5 — the back door from inside, something on the other side
s5 = svg(f'''
<rect width="{W}" height="{H}" fill="#06070b"/>
<polygon points="0,0 700,180 700,900 0,1080" fill="#0d0f16"/>
<polygon points="1920,0 1220,180 1220,900 1920,1080" fill="#0d0f16"/>
<polygon points="0,1080 700,900 1220,900 1920,1080" fill="#14110f"/>
<rect x="700" y="180" width="520" height="720" fill="#0a0b10"/>
<rect x="760" y="220" width="400" height="672" fill="#1e150f"/>
<rect x="800" y="260" width="320" height="250" fill="none" stroke="#120c08" stroke-width="8"/>
<rect x="800" y="560" width="320" height="280" fill="none" stroke="#120c08" stroke-width="8"/>
<rect x="1100" y="520" width="18" height="60" rx="6" fill="#6b5530"/>
<rect x="1090" y="460" width="40" height="22" fill="#3a2e1a"/>
<rect x="760" y="888" width="400" height="8" fill="#a8bde6"/>
<rect x="760" y="888" width="400" height="8" fill="#a8bde6" filter="url(#blur8)"/>
<polygon points="760,896 1160,896 1400,1080 520,1080" fill="#a8bde6" opacity="0.12"/>
<rect x="850" y="886" width="70" height="12" fill="#000"/>
<rect x="1000" y="886" width="70" height="12" fill="#000"/>
<polygon points="850,896 920,896 940,1080 800,1080" fill="#000" opacity="0.6"/>
<polygon points="1000,896 1070,896 1120,1080 990,1080" fill="#000" opacity="0.6"/>
<!-- narrator silhouette, foreground -->
<g fill="#020203">
<ellipse cx="620" cy="600" rx="70" ry="86"/>
<path d="M460 1080 C460 860 500 740 620 720 C740 740 790 860 790 1080Z"/>
</g>
{glow(960, 900, 200, "#a8bde6", 0.12)}
''')
save("s5", s5)

# S6 — through the frosted window: fresh snow, no tracks, no loaf
s6 = svg(f'''
<rect width="{W}" height="{H}" fill="#04050a"/>
<g clip-path="url(#w6)">
{back_door(bulb_on=True, with_loaf=False)}
<path d="M700 836 C820 820 1100 822 1210 836 L1210 846 L700 846Z" fill="#eef2f9"/>
<path d="M680 868 C820 850 1100 852 1240 868 L1240 880 L680 880Z" fill="#eef2f9"/>
{snow(120, 0.7)}
<rect width="{W}" height="{H}" fill="#9fb2d8" opacity="0.1"/>
</g>
<rect x="560" y="140" width="800" height="820" fill="none" stroke="#07080d" stroke-width="40"/>
<line x1="960" y1="140" x2="960" y2="960" stroke="#07080d" stroke-width="22"/>
<line x1="560" y1="540" x2="1360" y2="540" stroke="#07080d" stroke-width="22"/>
<g fill="#dfe8f7" opacity="0.35" filter="url(#blur8)">
<path d="M580 160 C640 170 660 220 580 300Z"/><path d="M1340 160 C1270 180 1290 240 1340 290Z"/>
<path d="M580 940 C650 900 700 930 760 940Z"/><path d="M1340 940 C1260 890 1200 930 1150 940Z"/>
</g>
<rect x="0" y="0" width="560" height="{H}" fill="#04050a"/><rect x="1360" y="0" width="560" height="{H}" fill="#04050a"/>
<rect x="0" y="0" width="{W}" height="140" fill="#04050a"/><rect x="0" y="960" width="{W}" height="120" fill="#06070c"/>
<rect x="500" y="960" width="920" height="30" fill="#14110f"/>
''', wallB + '<clipPath id="w6"><rect x="560" y="140" width="800" height="820"/></clipPath>')
save("s6", s6)

# S7 — the cold oven door creaks open; something in the dark
s7 = svg(f'''
<rect width="{W}" height="{H}" fill="#040406"/>
<path d="M560 900 L560 360 C560 220 740 150 960 150 C1180 150 1360 220 1360 360 L1360 900Z" fill="#141217"/>
{"".join(f'<line x1="560" y1="{y}" x2="1360" y2="{y}" stroke="#0b0a0d" stroke-width="4"/>' for y in range(260, 900, 50))}
{"".join(f'<line x1="{x + (20 if (y // 50) % 2 else 0)}" y1="{y}" x2="{x + (20 if (y // 50) % 2 else 0)}" y2="{y + 50}" stroke="#0b0a0d" stroke-width="4"/>' for y in range(260, 900, 50) for x in range(600, 1360, 90))}
<path d="M720 700 L720 520 C720 440 840 400 960 400 C1080 400 1200 440 1200 520 L1200 700Z" fill="#000"/>
{glow(960, 560, 160, "#5a0a0a", 0.35)}
{eyes(960, 545, gap=46, r=8)}
<!-- door hanging open, hinged at bottom -->
<polygon points="700,700 1220,700 1290,860 630,860" fill="#24222a"/>
<polygon points="700,700 1220,700 1225,712 695,712" fill="#3a3842"/>
<rect x="900" y="800" width="120" height="16" rx="8" fill="#55525e"/>
<rect x="0" y="860" width="{W}" height="220" fill="#08080b"/>
{fog(880, "#6a7590", 0.07)}
''')
save("s7", s7)

# S8 — behind me
def person_back(cx, base):
    return (f'<g fill="#1c2436" stroke="#5a6a8c" stroke-width="3"><ellipse cx="{cx}" cy="{base - 430}" rx="68" ry="82"/>'
            f'<path d="M{cx - 170} {base} C{cx - 170} {base - 220} {cx - 140} {base - 320} {cx} {base - 340} C{cx + 140} {base - 320} {cx + 170} {base - 220} {cx + 170} {base}Z"/></g>')

s8 = svg(f'''
<rect width="{W}" height="{H}" fill="#030305"/>
<rect x="1180" y="200" width="300" height="360" fill="#33405e" opacity="0.6"/>
{snow(60, 0.6, 1180, 1480, 200, 560, (1.2, 3), streak=25)}
<line x1="1330" y1="200" x2="1330" y2="560" stroke="#030305" stroke-width="12"/>
<line x1="1180" y1="380" x2="1480" y2="380" stroke="#030305" stroke-width="12"/>
<polygon points="1180,560 1480,560 1700,1080 760,1080" fill="#8fa3cc" opacity="0.07"/>
{glow(980, 520, 260, "#4a0a0a", 0.3)}
{figure(860, 1080, 980, "#000000")}
{eyes(860, 200, gap=34, r=7)}
{person_back(1020, 1080)}
<!-- the long hand on the shoulder -->
<path d="M915 420 C940 560 920 690 905 770" stroke="#000" stroke-width="24" fill="none" stroke-linecap="round"/>
<ellipse cx="925" cy="785" rx="34" ry="22" fill="#000"/>
<g stroke="#000" stroke-linecap="round" fill="none" stroke-width="11">
<path d="M930 775 C970 770 1000 780 1020 805 C1030 818 1034 835 1036 850"/>
<path d="M935 788 C965 790 990 805 1002 830 C1008 845 1010 860 1010 874"/>
<path d="M930 800 C950 812 965 830 972 852 C976 866 977 880 976 892"/>
<path d="M915 802 C918 822 920 840 916 860"/>
</g>
{fog(1000, "#55607a", 0.08)}
''')
save("s8", s8)
