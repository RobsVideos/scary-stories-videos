"""Scenes for The Runway Lights."""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *

def mountains(y, color, seed_pts):
    pts = " ".join(f"{x},{yy}" for x, yy in seed_pts)
    return f'<polygon points="0,{y} {pts} 1920,{y} 1920,1080 0,1080" fill="{color}"/>'

MT_FAR = mountains(620, "#1a2034", [(0,560),(180,420),(320,500),(520,330),(700,470),(860,380),(1040,300),(1220,450),(1400,360),(1600,470),(1780,390),(1920,450)])
MT_NEAR = mountains(700, "#10141f", [(0,620),(240,520),(420,600),(640,500),(820,610),(1100,560),(1300,620),(1500,520),(1700,600),(1920,560)])
SNOWCAPS = ('<g fill="#9aa6c4" opacity="0.35"><polygon points="520,330 480,380 545,365 570,385"/>'
            '<polygon points="1040,300 995,355 1055,340 1090,360"/><polygon points="1400,360 1365,400 1415,392 1440,405"/>'
            '<polygon points="180,420 150,455 200,448 215,460"/></g>')

def edge_lights(on=False, color="#3a3f52"):
    out = []
    for i in range(9):
        t = i / 8
        y = 700 + t * t * 370
        sp = 90 + t * 760
        r = 4 + t * 10
        for x in (960 - sp, 960 + sp):
            out.append(f'<rect x="{x - r/2:.0f}" y="{y - r*2:.0f}" width="{r:.0f}" height="{r*2:.0f}" fill="#0a0c12"/>')
            out.append(f'<circle cx="{x:.0f}" cy="{y - r*2:.0f}" r="{r*0.7:.1f}" fill="{color}"/>')
            if on:
                out.append(glow(int(x), int(y - r*2), int(r*3), color, 0.7))
    return "".join(out)

RUNWAY = ('<polygon points="900,700 1020,700 1700,1080 220,1080" fill="#cfd6e6" opacity="0.16"/>'
          + "".join(f'<rect x="{956 - i*2}" y="{720 + i*i*9}" width="{8 + i*4}" height="{10 + i*7}" fill="#dfe5f2" opacity="0.18"/>' for i in range(1, 10)))

# S1 — the airstrip at night, small office shack with one lit window
shack = ('<g fill="#07080d"><rect x="1180" y="600" width="260" height="140"/><polygon points="1165,605 1310,540 1455,605"/>'
         '<rect x="1390" y="470" width="14" height="140"/><rect x="1350" y="455" width="94" height="22"/></g>'
         + lit_window(1220, 640, 70, 52)
         + '<path d="M1404 476 l70 14 l-4 18 l-66 -8z" fill="#b8402e"/><path d="M1474 490 l40 8 l-3 14 l-41 -4z" fill="#e8e2d6" opacity="0.8"/>')
save("s1", svg(f'''
<rect width="{W}" height="{H}" fill="url(#sk1)"/>{stars(220, 520)}
{moon(560, 200, 70)}
{MT_FAR}{SNOWCAPS}{MT_NEAR}
<rect x="0" y="690" width="1920" height="390" fill="#2a3246"/>
<rect x="0" y="690" width="1920" height="390" fill="url(#snow)"/>
{RUNWAY}{edge_lights(False)}
{shack}
{fog(690, "#aab3c8", 0.16, 70)}
''', sky("sk1", "#04060e", "#141a33", "#2c3350") + '<linearGradient id="snow" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3d4762" stop-opacity="0.6"/><stop offset="1" stop-color="#11141e" stop-opacity="0.9"/></linearGradient>'))

# S2 — the radio desk, 2 a.m.
radio = '''
<rect x="700" y="520" width="520" height="230" rx="14" fill="#1b1a1d" stroke="#2c2a2e" stroke-width="6"/>
<rect x="730" y="550" width="250" height="90" rx="6" fill="#2b1d0c"/>
<rect x="730" y="550" width="250" height="90" rx="6" fill="#ffad42" opacity="0.55"/>
''' + "".join(f'<line x1="{745 + i*22}" y1="560" x2="{745 + i*22}" y2="{575 if i%2 else 585}" stroke="#3a2608" stroke-width="3"/>' for i in range(11)) + '''
<line x1="850" y1="555" x2="850" y2="635" stroke="#c02a1e" stroke-width="4"/>
<circle cx="1060" cy="600" r="44" fill="#0e0d10" stroke="#3b383e" stroke-width="5"/><line x1="1060" y1="600" x2="1080" y2="568" stroke="#8a8590" stroke-width="5"/>
<circle cx="1160" cy="600" r="30" fill="#0e0d10" stroke="#3b383e" stroke-width="5"/>
<g fill="#0c0b0e">''' + "".join(f'<rect x="{740 + i*24}" y="670" width="14" height="56" rx="4"/>' for i in range(10)) + '''</g>
<circle cx="1150" cy="690" r="10" fill="#ff3b2f"/>''' + glow(1150, 690, 24, "#ff3b2f", 0.8) + '''
<path d="M1220 640 C1300 650 1310 760 1250 800 C1220 820 1180 830 1160 830" stroke="#0c0b0e" stroke-width="10" fill="none"/>
<rect x="1110" y="800" width="80" height="44" rx="12" fill="#121115"/>
'''
save("s2", svg(f'''
<rect width="{W}" height="{H}" fill="#0f1016"/>
<rect x="560" y="120" width="800" height="330" fill="#06070c" stroke="#1d1e26" stroke-width="18"/>
<g opacity="0.8">{stars(40, 0)}</g>
<line x1="960" y1="120" x2="960" y2="450" stroke="#1d1e26" stroke-width="12"/>
<path d="M560 400 L760 300 L860 360 L960 290 L1110 370 L1360 320 L1360 450 L560 450Z" fill="#141a2a"/>
<g fill="#c9cfe0" opacity="0.25">{"".join(f'<circle cx="{560 + i*37 % 800}" cy="{140 + (i*53) % 300}" r="2"/>' for i in range(40))}</g>
<rect x="0" y="750" width="1920" height="330" fill="#1c140e"/>
<rect x="0" y="750" width="1920" height="16" fill="#2a1e14"/>
{glow(860, 600, 260, "#ffad42", 0.18)}
{radio}
<g transform="translate(1340 360)"><circle r="60" fill="#d9d2c0"/><circle r="60" fill="none" stroke="#2a2620" stroke-width="8"/>
<line x1="0" y1="0" x2="0" y2="-40" stroke="#111" stroke-width="6" transform="rotate(60)"/><line x1="0" y1="0" x2="0" y2="-26" stroke="#111" stroke-width="7"/></g>
<rect x="430" y="780" width="200" height="140" fill="#cdbf9e" transform="rotate(-6 530 850)"/>
<g stroke="#6b5b3c" stroke-width="3" transform="rotate(-6 530 850)">{"".join(f'<line x1="445" y1="{805+i*18}" x2="615" y2="{805+i*18}"/>' for i in range(6))}</g>
'''))

# S3 — hand hovering over the runway light switch
save("s3", svg(f'''
<rect width="{W}" height="{H}" fill="#0c0d12"/>
<rect x="620" y="200" width="680" height="700" rx="18" fill="#22252d" stroke="#33363f" stroke-width="8"/>
{"".join(f'<circle cx="{x}" cy="{y}" r="9" fill="#14161b"/>' for x in (660,1260) for y in (240,860))}
<rect x="760" y="270" width="400" height="70" fill="#d8d1bd"/>
<text x="960" y="320" text-anchor="middle" font-family="{SANS}" font-size="40" font-weight="bold" fill="#1a1a1a" letter-spacing="4">RWY LIGHTS</text>
<rect x="870" y="420" width="180" height="300" rx="14" fill="#15171c" stroke="#3a3d46" stroke-width="6"/>
<rect x="925" y="590" width="70" height="110" rx="10" fill="#5a5f6b"/>
<rect x="925" y="590" width="70" height="20" rx="6" fill="#7d8391"/>
<text x="960" y="460" text-anchor="middle" font-family="{SANS}" font-size="26" fill="#8a8f9a">ON</text>
<text x="960" y="760" text-anchor="middle" font-family="{SANS}" font-size="26" fill="#8a8f9a">OFF</text>
<circle cx="1180" cy="470" r="14" fill="#3a1410"/>
<path d="M960 1080 C930 980 930 900 950 840 C960 810 990 800 1010 820 L1060 760 C1075 742 1100 752 1092 775 L1060 840 L1110 790 C1125 775 1150 790 1138 810 L1090 870 L1120 850 C1138 840 1152 860 1138 876 L1080 940 C1070 1000 1060 1040 1070 1080Z" fill="#050407"/>
{glow(1180, 470, 40, "#ff3b2f", 0.25)}
'''))

# S4 — dark sky over the mountains, a faint blinking light in the cloud
clouds = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#2a3047" opacity="0.55" filter="url(#blur30)"/>'
                 for x, y, rx, ry in [(300,180,420,90),(900,150,520,110),(1500,200,460,100),(700,260,600,80),(1300,280,500,90)])
save("s4", svg(f'''
<rect width="{W}" height="{H}" fill="url(#sk4)"/>{stars(80, 300, 0.4)}
{clouds}
<circle cx="1010" cy="215" r="11" fill="#ff3b2f"/>{glow(1010, 215, 50, "#ff3b2f", 0.8)}
<circle cx="930" cy="226" r="6" fill="#e8eefc" opacity="0.8"/>{glow(930, 226, 34, "#cfd9ff", 0.5)}
<ellipse cx="960" cy="235" rx="300" ry="60" fill="#3a4260" opacity="0.5" filter="url(#blur30)"/>
{MT_FAR}{SNOWCAPS}{MT_NEAR}
<rect x="0" y="690" width="1920" height="390" fill="#141927"/>
{RUNWAY}{edge_lights(False)}
{fog(640, "#aab3c8", 0.2, 120)}
''', sky("sk4", "#03040a", "#10142a", "#262c45")))

# S5 — dawn: the runway, smooth unbroken snow, a small figure (me)
save("s5", svg(f'''
<rect width="{W}" height="{H}" fill="url(#sk5)"/>
{glow(960, 560, 300, "#f2b48a", 0.35)}
{MT_FAR.replace("#1a2034", "#4a4f6e")}{MT_NEAR.replace("#10141f", "#3a3e58")}
<rect x="0" y="690" width="1920" height="390" fill="#6e7391"/>
<polygon points="900,700 1020,700 1700,1080 220,1080" fill="#9ea4bf"/>
{"".join(f'<rect x="{956 - i*2}" y="{720 + i*i*9}" width="{8 + i*4}" height="{10 + i*7}" fill="#ffffff" opacity="0.35"/>' for i in range(1, 10))}
{edge_lights(False, "#5a5f78")}
<g transform="translate(960 0)">{figure(0, 800, 120, "#11121c")}</g>
<path d="M960 1080 L960 805" stroke="#8d93ad" stroke-width="3" stroke-dasharray="4 14" opacity="0.6"/>
{fog(700, "#f3e1d6", 0.25, 90)}
''', sky("sk5", "#2b2f52", "#7a6c8e", "#e0a98e")))

# S6 — the radio again; the clock says two
save("s6", svg(f'''
<rect width="{W}" height="{H}" fill="#0b0c11"/>
{glow(960, 520, 360, "#ffad42", 0.12)}
<rect x="560" y="300" width="800" height="380" rx="20" fill="#1b1a1d" stroke="#2c2a2e" stroke-width="8"/>
<rect x="610" y="350" width="440" height="160" rx="8" fill="#2b1d0c"/>
<rect x="610" y="350" width="440" height="160" rx="8" fill="#ffad42" opacity="0.6"/>
{"".join(f'<line x1="{630 + i*38}" y1="365" x2="{630 + i*38}" y2="{390 if i%2 else 405}" stroke="#3a2608" stroke-width="4"/>' for i in range(11))}
<line x1="820" y1="355" x2="820" y2="505" stroke="#c02a1e" stroke-width="6"/>
<circle cx="1190" cy="430" r="80" fill="#0e0d10" stroke="#3b383e" stroke-width="8"/><line x1="1190" y1="430" x2="1225" y2="372" stroke="#8a8590" stroke-width="8"/>
<g fill="#0c0b0e">{"".join(f'<rect x="{620 + i*40}" y="560" width="24" height="90" rx="6"/>' for i in range(10))}</g>
<circle cx="1230" cy="600" r="16" fill="#ff3b2f"/>{glow(1230, 600, 40, "#ff3b2f", 0.9)}
<rect x="700" y="80" width="520" height="150" rx="12" fill="#050506" stroke="#1d1d22" stroke-width="6"/>
<text x="960" y="188" text-anchor="middle" font-family="{MONO}" font-size="110" fill="#ff3b2f">2:00</text>
{glow(960, 155, 120, "#ff3b2f", 0.25)}
'''))

# S7 — the shack from outside; huge landing lights glare out of the fog, coming low toward the window
save("s7", svg(f'''
<rect width="{W}" height="{H}" fill="url(#sk7)"/>
{MT_FAR}{MT_NEAR}
<rect x="0" y="690" width="1920" height="390" fill="#161b29"/>
{edge_lights(False)}
{fog(560, "#aab3c8", 0.28, 200)}
<ellipse cx="1000" cy="420" rx="420" ry="40" fill="#05060a" opacity="0.85" filter="url(#blur8)"/>
<path d="M600 420 L1400 420" stroke="#05060a" stroke-width="18" opacity="0.8"/>
<circle cx="880" cy="440" r="18" fill="#fffbe8"/><circle cx="1120" cy="440" r="18" fill="#fffbe8"/>
{glow(880, 440, 90, "#fff3cf", 0.9)}{glow(1120, 440, 90, "#fff3cf", 0.9)}
<polygon points="870,450 890,450 1060,900 760,900" fill="#fff3cf" opacity="0.10"/>
<polygon points="1110,450 1130,450 1210,900 930,900" fill="#fff3cf" opacity="0.10"/>
<circle cx="1000" cy="405" r="9" fill="#ff3b2f"/>{glow(1000, 405, 30, "#ff3b2f", 0.8)}
<g fill="#05060a"><rect x="820" y="760" width="300" height="170"/><polygon points="800,765 970,690 1140,765"/></g>
{lit_window(880, 810, 90, 66)}
{glow(925, 843, 140, "#ffb54a", 0.35)}
{grass(1080, 200, "#07080c", (20, 50))}
''', sky("sk7", "#020309", "#0d1124", "#1f2540")))
