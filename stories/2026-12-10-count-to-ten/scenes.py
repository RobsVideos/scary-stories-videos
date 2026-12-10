"""Scenes for Count to Ten (1920x1080 SVG each)."""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *

# ---------- shared hallway ----------
def hallway(extra="", closet_open=0, closet_glow=0.0, dim=0.0, eyes_in=False):
    # one-point perspective hall, vanishing to the closet door at the end
    boards = "".join(f'<line x1="960" y1="640" x2="{x}" y2="1080" stroke="#140d0b" stroke-width="3"/>' for x in range(-800, 2800, 150))
    frames = ""
    # side doors (left & right) in perspective
    for (x1, x2, side) in ((180, 360, "L"), (520, 620, "L")):
        y1t = 300 - (760 - x1) * 300 / 760 * 0.55; y2t = 300 - (760 - x2) * 300 / 760 * 0.55
        y1b = 660 + (760 - x1) * 420 / 760; y2b = 660 + (760 - x2) * 420 / 760
        frames += f'<polygon points="{x1},{y1t + 120:.0f} {x2},{y2t + 60:.0f} {x2},{y2b:.0f} {x1},{y1b:.0f}" fill="#100b0b" stroke="#24191a" stroke-width="6"/>'
        frames += f'<circle cx="{x2 - 18}" cy="{(y2t + y2b) / 2 + 30:.0f}" r="6" fill="#6d5530"/>'
    for (x1, x2) in ((1740, 1560), (1400, 1300)):
        y1t = 300 - (x1 - 1160) * 300 / 760 * 0.55; y2t = 300 - (x2 - 1160) * 300 / 760 * 0.55
        y1b = 660 + (x1 - 1160) * 420 / 760; y2b = 660 + (x2 - 1160) * 420 / 760
        frames += f'<polygon points="{x1},{y1t + 120:.0f} {x2},{y2t + 60:.0f} {x2},{y2b:.0f} {x1},{y1b:.0f}" fill="#100b0b" stroke="#24191a" stroke-width="6"/>'
    # picture frames on walls
    frames += '<polygon points="420,330 500,350 500,450 420,440" fill="#1c1414" stroke="#3a2a1c" stroke-width="5"/>'
    frames += '<polygon points="1420,350 1500,330 1500,440 1420,450" fill="#1c1414" stroke="#3a2a1c" stroke-width="5"/>'
    # closet door at the end (opens inward to the left)
    gap = closet_open
    closet = f'''
<rect x="850" y="330" width="220" height="330" fill="#2a1c16"/>
<rect x="862" y="342" width="196" height="318" fill="#050304"/>
<rect x="{862 + gap}" y="342" width="{196 - gap}" height="318" fill="#3a271c"/>
<rect x="{880 + gap}" y="365" width="{max(0, 160 - gap)}" height="120" fill="none" stroke="#24170f" stroke-width="5"/>
<rect x="{880 + gap}" y="505" width="{max(0, 160 - gap)}" height="130" fill="none" stroke="#24170f" stroke-width="5"/>
<circle cx="{1040}" cy="505" r="7" fill="#b08c3e"/>
<rect x="862" y="342" width="{gap}" height="318" fill="#8a1414" opacity="{closet_glow}"/>
'''
    if eyes_in and gap > 20:
        closet += eyes(862 + gap / 2, 560, gap=16, r=4)
    return svg(f'''
<rect width="{W}" height="{H}" fill="#120c0c"/>
<polygon points="0,0 760,300 760,660 0,1080" fill="url(#wallL)"/>
<polygon points="1920,0 1160,300 1160,660 1920,1080" fill="url(#wallR)"/>
<polygon points="0,0 1920,0 1160,300 760,300" fill="#0b0708"/>
<polygon points="0,1080 760,660 1160,660 1920,1080" fill="#2a1a12"/>
<g clip-path="url(#floor)">{boards}</g>
<rect x="760" y="300" width="400" height="360" fill="#1e1414"/>
{frames}
{closet}
<polygon points="760,660 1160,660 1500,1080 420,1080" fill="#3a2418" opacity="0.6"/>
<ellipse cx="960" cy="150" rx="90" ry="30" fill="#f4c27a" opacity="{0.9 - dim}"/>
<circle cx="960" cy="200" r="380" fill="#ffb760" opacity="{0.14 - dim * 0.14:.2f}" filter="url(#blur60)"/>
{extra}
<rect width="{W}" height="{H}" fill="#000" opacity="{dim}"/>
''', '''<linearGradient id="wallL" x1="0" x2="1"><stop offset="0" stop-color="#3a2a22"/><stop offset="1" stop-color="#1d1412"/></linearGradient>
<linearGradient id="wallR" x1="1" x2="0"><stop offset="0" stop-color="#3a2a22"/><stop offset="1" stop-color="#1d1412"/></linearGradient>
<clipPath id="floor"><polygon points="0,1080 760,660 1160,660 1920,1080"/></clipPath>''')

def kid(cx, base, h, color="#060405", hair=False):
    """Small child silhouette (seen from behind)."""
    r = h * 0.14
    body = (f'<g fill="{color}"><circle cx="{cx}" cy="{base - h + r:.0f}" r="{r:.0f}"/>'
            f'<path d="M{cx - h * .17:.0f} {base - h * .62:.0f} Q{cx} {base - h * .78:.0f} {cx + h * .17:.0f} {base - h * .62:.0f} '
            f'L{cx + h * .2:.0f} {base - h * .3:.0f} L{cx + h * .12:.0f} {base - h * .3:.0f} L{cx + h * .12:.0f} {base} L{cx + h * .02:.0f} {base} '
            f'L{cx} {base - h * .22:.0f} L{cx - h * .02:.0f} {base} L{cx - h * .12:.0f} {base} L{cx - h * .12:.0f} {base - h * .3:.0f} L{cx - h * .2:.0f} {base - h * .3:.0f} Z"/>')
    if hair:
        body += f'<path d="M{cx - r:.0f} {base - h + r:.0f} Q{cx - r * 1.3:.0f} {base - h + r * 3:.0f} {cx - r * .6:.0f} {base - h + r * 3.2:.0f} L{cx + r * .6:.0f} {base - h + r * 3.2:.0f} Q{cx + r * 1.3:.0f} {base - h + r * 3:.0f} {cx + r:.0f} {base - h + r:.0f} Z"/>'
    return body + '</g>'

def teen(cx, base, h=560, color="#050304", hands_up=False):
    """Babysitter silhouette from behind."""
    hw = h * 0.12
    g = (f'<g fill="{color}"><ellipse cx="{cx}" cy="{base - h * .9:.0f}" rx="{h * .075:.0f}" ry="{h * .09:.0f}"/>'
         f'<path d="M{cx - h * .07:.0f} {base - h * .9:.0f} Q{cx - h * .1:.0f} {base - h * .7:.0f} {cx - h * .05:.0f} {base - h * .66:.0f} L{cx + h * .05:.0f} {base - h * .66:.0f} Q{cx + h * .1:.0f} {base - h * .7:.0f} {cx + h * .07:.0f} {base - h * .9:.0f}Z"/>'
         f'<path d="M{cx - hw:.0f} {base} L{cx - hw * .9:.0f} {base - h * .5:.0f} C{cx - hw * 1.3:.0f} {base - h * .74:.0f} {cx - hw * .8:.0f} {base - h * .8:.0f} {cx:.0f} {base - h * .8:.0f} '
         f'C{cx + hw * .8:.0f} {base - h * .8:.0f} {cx + hw * 1.3:.0f} {base - h * .74:.0f} {cx + hw * .9:.0f} {base - h * .5:.0f} L{cx + hw:.0f} {base} Z"/>')
    if hands_up:
        g += (f'<path d="M{cx - hw * 1.1:.0f} {base - h * .74:.0f} L{cx - hw * .7:.0f} {base - h * .86:.0f}" stroke="{color}" stroke-width="{h * .035:.0f}" stroke-linecap="round"/>'
              f'<path d="M{cx + hw * 1.1:.0f} {base - h * .74:.0f} L{cx + hw * .7:.0f} {base - h * .86:.0f}" stroke="{color}" stroke-width="{h * .035:.0f}" stroke-linecap="round"/>')
    else:
        g += (f'<path d="M{cx - hw * 1.1:.0f} {base - h * .74:.0f} L{cx - hw * 1.5:.0f} {base - h * .36:.0f}" stroke="{color}" stroke-width="{h * .035:.0f}" stroke-linecap="round"/>'
              f'<path d="M{cx + hw * 1.1:.0f} {base - h * .74:.0f} L{cx + hw * 1.5:.0f} {base - h * .36:.0f}" stroke="{color}" stroke-width="{h * .035:.0f}" stroke-linecap="round"/>')
    return g + '</g>'

# S1 — suburban house at night, parents' taillights leaving
road = '<path d="M0 900 L1920 880 L1920 1080 L0 1080Z" fill="#0c0b13"/>'
save("s1", svg(f'''
<rect width="{W}" height="{H}" fill="url(#sky1)"/>
{stars(140, 520)}
{moon(1500, 200, 80)}
<path d="M0 760 C400 740 1400 740 1920 750 L1920 1080 L0 1080Z" fill="#131020"/>
{dead_tree(300, 780, 380)}
<g fill="#08070d">
<polygon points="650,780 650,480 960,300 1270,480 1270,780"/>
<polygon points="1270,780 1270,580 1480,580 1480,780"/>
<polygon points="1250,590 1375,520 1500,590"/>
<rect x="1100" y="330" width="44" height="110"/>
<rect x="880" y="660" width="90" height="120" fill="#0c0a12"/>
</g>
{lit_window(730, 520, 90, 100)}
{lit_window(1090, 520, 90, 100)}
{lit_window(730, 660, 90, 90)}
<rect x="1000" y="650" width="60" height="110" fill="#ffb54a" opacity="0.9"/>
{glow(1030, 700, 60, "#ffb54a", 0.5)}

{road}
<g>
<path d="M1040 895 q20 -55 90 -60 h150 q60 5 80 60 z" fill="#05040a"/>
<rect x="1030" y="870" width="340" height="44" rx="12" fill="#05040a"/>
<rect x="1036" y="878" width="34" height="16" rx="4" fill="#ff2a2a"/>
<rect x="1330" y="878" width="34" height="16" rx="4" fill="#ff2a2a"/>
{glow(1053, 886, 40, "#ff2a2a", 0.8)}{glow(1347, 886, 40, "#ff2a2a", 0.8)}
<polygon points="1030,900 1370,900 1500,1080 900,1080" fill="#ff2a2a" opacity="0.07"/>
<circle cx="1090" cy="918" r="24" fill="#020104"/><circle cx="1310" cy="918" r="24" fill="#020104"/>
</g>
{fog(820, op=0.12)}
{grass(1080, 200, "#07060d", (16, 40))}
''', sky("sky1", "#05060f", "#1b1638", "#3b2343")))

# S2 — the list on the fridge
save("s2", svg(f'''
<rect width="{W}" height="{H}" fill="#1a1512"/>
<rect x="560" y="0" width="800" height="{H}" rx="20" fill="url(#fridge)"/>
<rect x="560" y="340" width="800" height="10" fill="#7d776c"/>
<rect x="1300" y="120" width="22" height="180" rx="10" fill="#8f897c"/>
<rect x="1300" y="420" width="22" height="300" rx="10" fill="#8f897c"/>
<g transform="rotate(-3 960 620)">
<rect x="700" y="390" width="520" height="620" fill="#efe6cf"/>
<g stroke="#9fb4d8" stroke-width="2" opacity="0.6">{''.join(f'<line x1="700" y1="{y}" x2="1220" y2="{y}"/>' for y in range(460, 1000, 52))}</g>
<g font-family="DejaVu Sans, sans-serif" fill="#3a3550" font-size="34">
<text x="740" y="450">Bedtime 8:30</text>
<text x="740" y="502">No peanuts (Sam)</text>
<text x="740" y="554">Lily needs nightlight</text>
</g>
<text x="740" y="650" font-family="DejaVu Sans, sans-serif" font-weight="bold" font-size="48" fill="#8c1414">ONLY COUNT TO 10</text>
<path d="M738 668 L1150 664" stroke="#8c1414" stroke-width="6"/>
<path d="M742 684 L1140 682" stroke="#8c1414" stroke-width="5"/>
<text x="740" y="760" font-family="DejaVu Sans, sans-serif" font-size="34" fill="#3a3550">Home by 11</text>
</g>
<circle cx="960" cy="400" r="34" fill="#b3261e"/><circle cx="950" cy="390" r="10" fill="#e66" opacity="0.6"/>
<rect x="600" y="80" width="120" height="90" rx="10" fill="#4a6a8a" transform="rotate(5 660 125)"/>
<circle cx="1220" cy="200" r="40" fill="#c99a2e"/>
<rect x="1080" y="60" width="160" height="110" fill="#d9d0c0" transform="rotate(-6 1160 115)"/>
<path d="M1100 150 l20 -40 l20 30 l20 -50 l30 60" stroke="#5a7a4a" stroke-width="6" fill="none" transform="rotate(-6 1160 115)"/>
{glow(960, 500, 420, "#ffd8a0", 0.10)}
''', '''<linearGradient id="fridge" x1="0" x2="1"><stop offset="0" stop-color="#5c574e"/><stop offset="0.5" stop-color="#7a7468"/><stop offset="1" stop-color="#4a463f"/></linearGradient>'''))

# S3 — babysitter counting with eyes covered, facing the wall
save("s3", hallway(extra=teen(740, 1120, 700, hands_up=True)))

# S4 — the living room: little feet under the curtain, staircase
save("s4", svg(f'''
<rect width="{W}" height="{H}" fill="#120d10"/>
<rect x="0" y="0" width="{W}" height="820" fill="url(#wall4)"/>
<rect x="0" y="820" width="{W}" height="260" fill="#24170f"/>
<g stroke="#140d0a" stroke-width="3">{''.join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in (870, 940, 1020))}</g>
<rect x="560" y="140" width="500" height="560" fill="#0d1530"/>
<rect x="560" y="140" width="500" height="560" fill="#5f78b8" opacity="0.18"/>
{moon(880, 300, 40)}
<path d="M520 110 Q560 460 540 830 L720 830 Q690 460 700 110Z" fill="#4a1f22"/>
<path d="M900 110 Q860 460 880 820 L1100 820 Q1110 460 1100 110Z" fill="#5a2429"/>
<g stroke="#2e1214" stroke-width="5" fill="none" opacity="0.8">
<path d="M940 120 Q930 450 940 810"/><path d="M990 120 Q985 450 995 815"/><path d="M1045 120 Q1050 450 1050 815"/></g>
<rect x="500" y="100" width="640" height="16" rx="8" fill="#1a0e0a"/>
<ellipse cx="955" cy="830" rx="32" ry="13" fill="#e8d6c0"/>
<ellipse cx="1025" cy="830" rx="32" ry="13" fill="#e8d6c0"/>
<rect x="930" y="808" width="44" height="20" rx="8" fill="#c26aa0"/><rect x="1000" y="808" width="44" height="20" rx="8" fill="#c26aa0"/>
<g fill="#0a0708">
<polygon points="1250,820 1250,780 1330,780 1330,720 1410,720 1410,660 1490,660 1490,600 1570,600 1570,540 1650,540 1650,480 1920,480 1920,820"/>
</g>
<rect x="1300" y="560" width="14" height="260" fill="#1d120c"/>
<path d="M1300 560 L1700 360" stroke="#1d120c" stroke-width="14"/>
<rect x="1150" y="600" width="80" height="220" fill="#160e0b"/>
<rect x="160" y="560" width="300" height="160" rx="30" fill="#1b1416"/>
<rect x="140" y="660" width="340" height="120" rx="30" fill="#221a1c"/>
<rect x="320" y="200" width="40" height="90" fill="#2a1d14"/>
{glow(1600, 820, 90, "#ffb54a", 0.0)}
{glow(810, 420, 360, "#7d95d8", 0.12)}
{fog(900, op=0.05)}
''', '''<linearGradient id="wall4" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b1418"/><stop offset="1" stop-color="#2f2220"/></linearGradient>'''))

# S5 — the dark closet at the end of the hall, door ajar
save("s5", hallway(closet_open=40, closet_glow=0.25, dim=0.25))

# S6 — closer: the gap, two small eyes low down
save("s6", svg(f'''
<rect width="{W}" height="{H}" fill="#0f0a09"/>
<rect x="560" y="0" width="840" height="{H}" fill="#2a1c16"/>
<rect x="600" y="0" width="760" height="{H}" fill="#030203"/>
<rect x="600" y="0" width="760" height="{H}" fill="#6a0f0f" opacity="0.25"/>
<rect x="860" y="0" width="500" height="{H}" fill="url(#door6)"/>
<rect x="920" y="60" width="380" height="380" fill="none" stroke="#24170f" stroke-width="10"/>
<rect x="920" y="520" width="380" height="460" fill="none" stroke="#24170f" stroke-width="10"/>
<circle cx="1320" cy="560" r="18" fill="#b08c3e"/>
<rect x="840" y="0" width="22" height="{H}" fill="#000" opacity="0.6" filter="url(#blur8)"/>
<g stroke="#1a1414" stroke-width="6" fill="none">
<path d="M610 120 L840 120"/><path d="M640 120 Q650 260 630 380"/><path d="M700 120 Q720 300 690 420"/><path d="M770 120 Q780 260 760 360"/></g>
<rect x="620" y="300" width="60" height="140" rx="20" fill="#120c0d"/>
<rect x="700" y="340" width="70" height="120" rx="20" fill="#160e0f"/>
{eyes(745, 700, gap=46, r=8)}
<ellipse cx="745" cy="780" rx="70" ry="120" fill="#000" opacity="0.5" filter="url(#blur30)"/>
<rect x="0" y="0" width="560" height="{H}" fill="#140e0d"/>
<rect x="1400" y="0" width="520" height="{H}" fill="#140e0d"/>
<rect x="0" y="1000" width="{W}" height="80" fill="#1d130e"/>
<polygon points="600,1000 840,1000 900,1080 560,1080" fill="#8a1414" opacity="0.18"/>
''', '''<linearGradient id="door6" x1="0" x2="1"><stop offset="0" stop-color="#2a1b13"/><stop offset="1" stop-color="#4a3122"/></linearGradient>'''))

# S7 — the twins holding the babysitter's hands, all facing the closet
s7extra = (teen(760, 1150, 700) + kid(600, 1110, 330, hair=True) + kid(940, 1110, 310)
           + '<path d="M630 900 L680 895" stroke="#050304" stroke-width="22" stroke-linecap="round"/>'
           + '<path d="M915 905 L855 895" stroke="#050304" stroke-width="22" stroke-linecap="round"/>')
save("s7", hallway(extra=s7extra, closet_open=90, closet_glow=0.35, dim=0.15, eyes_in=True))

# S8 — closet wide open; something small stands inside; the stairs to hide
save("s8", svg(f'''
<rect width="{W}" height="{H}" fill="#080505"/>
<rect x="640" y="140" width="640" height="900" fill="#2a1c16"/>
<rect x="670" y="170" width="580" height="870" fill="#020101"/>
{glow(960, 700, 300, "#8a1414", 0.5)}
<g stroke="#1a1010" stroke-width="7" fill="none">
<line x1="680" y1="300" x2="1240" y2="300"/>
<path d="M760 300 l-30 40 h60z"/><path d="M900 300 l-30 40 h60z"/><path d="M1080 300 l-30 40 h60z"/></g>
<rect x="720" y="340" width="70" height="230" rx="16" fill="#120a0a"/>
<rect x="1060" y="340" width="90" height="200" rx="16" fill="#120a0a"/>
{kid(960, 1000, 340, color="#000", hair=True)}
{eyes(960, 712, gap=30, r=6)}
<polygon points="200,140 640,170 640,1040 200,1080" fill="#3a271c"/>
<polygon points="230,200 600,220 600,560 230,560" fill="none" stroke="#24170f" stroke-width="8"/>
<polygon points="230,620 600,620 600,980 230,1010" fill="none" stroke="#24170f" stroke-width="8"/>
<rect x="0" y="0" width="200" height="{H}" fill="#110b0a"/>
<rect x="1280" y="0" width="640" height="{H}" fill="#120c0b"/>
<rect x="0" y="1040" width="{W}" height="40" fill="#1d130e"/>
<polygon points="670,1040 1250,1040 1500,1080 420,1080" fill="#8a1414" opacity="0.25"/>
{fog(1000, color="#5a2020", op=0.15)}
'''))
print("drew s1-s8")
