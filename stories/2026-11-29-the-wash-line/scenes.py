"""Scenes for The Wash Line."""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *

SHEET_DEFS = '''
<linearGradient id="sheetG" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="#9aa3b8"/><stop offset="0.5" stop-color="#d9dde8"/><stop offset="1" stop-color="#8e97ad"/></linearGradient>
<linearGradient id="sheetDim" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="#5d6478"/><stop offset="0.5" stop-color="#8c93a6"/><stop offset="1" stop-color="#565d70"/></linearGradient>
<radialGradient id="headSh" cx="0.5" cy="0.5" r="0.5"><stop offset="0.55" stop-color="#e8ebf2" stop-opacity="0"/><stop offset="1" stop-color="#2b3040" stop-opacity="0.75"/></radialGradient>
'''


def sheet(x, top, w=170, h=300, flap=0.0, fill="url(#sheetG)", op=1.0):
    """A sheet pinned at (x..x+w, top). flap>0 = blown sideways with rippled hem."""
    dx = flap * 90
    hem = top + h
    bot = (f"C{x + w + dx - w * .2:.0f} {hem + 25 * flap:.0f} {x + w * .7 + dx:.0f} {hem - 30 * flap:.0f} {x + w * .5 + dx:.0f} {hem:.0f} "
           f"C{x + w * .3 + dx:.0f} {hem + 30 * flap:.0f} {x + w * .15 + dx:.0f} {hem - 20 * flap:.0f} {x + dx * .8:.0f} {hem - 10 * flap:.0f}")
    d = (f"M{x} {top} L{x + w} {top} C{x + w + dx * .3:.0f} {top + h * .4:.0f} {x + w + dx * .8:.0f} {top + h * .7:.0f} {x + w + dx:.0f} {hem - 8 * flap:.0f} "
         f"{bot} C{x + dx * .5:.0f} {top + h * .6:.0f} {x + dx * .1:.0f} {top + h * .3:.0f} {x} {top} Z")
    folds = "".join(f'<path d="M{x + w * f:.0f} {top + 6} C{x + w * f + dx * .3:.0f} {top + h * .4:.0f} {x + w * f + dx * .6:.0f} {top + h * .7:.0f} {x + w * f + dx * .95:.0f} {hem - 12:.0f}" stroke="#4a5166" stroke-width="3" opacity="0.35" fill="none"/>' for f in (.3, .62))
    pins = f'<rect x="{x + 10}" y="{top - 14}" width="8" height="24" fill="#3a2a1c"/><rect x="{x + w - 18}" y="{top - 14}" width="8" height="24" fill="#3a2a1c"/>'
    return f'<g opacity="{op}"><path d="{d}" fill="{fill}"/>{folds}{pins}</g>'


def still_sheet(x, top, w=170, h=300, fill="url(#sheetG)", shade=0.9):
    """A sheet hanging dead straight with a head-and-shoulders shape pressing out from behind."""
    cx = x + w / 2
    d = f"M{x} {top} L{x + w} {top} L{x + w + 6} {top + h} L{x - 6} {top + h} Z"
    shape = (f'<g opacity="{shade}">'
             f'<ellipse cx="{cx}" cy="{top + 78}" rx="34" ry="42" fill="#30364a" opacity="0.55" filter="url(#blur8)"/>'
             f'<ellipse cx="{cx - 6}" cy="{top + 70}" rx="22" ry="28" fill="#f4f6fb" opacity="0.8" filter="url(#blur8)"/>'
             f'<path d="M{x + 8} {top + 190} C{x + 20} {top + 140} {cx - 40} {top + 130} {cx} {top + 128} C{cx + 40} {top + 130} {x + w - 20} {top + 140} {x + w - 8} {top + 190}" stroke="#30364a" stroke-width="16" opacity="0.5" fill="none" filter="url(#blur8)"/>'
             f'<path d="M{cx - 20} {top + 120} L{cx - 30} {top + h}" stroke="#3a4054" stroke-width="5" opacity="0.4"/>'
             f'<path d="M{cx + 22} {top + 120} L{cx + 34} {top + h}" stroke="#3a4054" stroke-width="5" opacity="0.4"/>'
             f'</g>')
    pins = f'<rect x="{x + 10}" y="{top - 14}" width="8" height="24" fill="#3a2a1c"/><rect x="{x + w - 18}" y="{top - 14}" width="8" height="24" fill="#3a2a1c"/>'
    return f'<g><path d="{d}" fill="{fill}"/>{shape}{pins}</g>'


def reeds(y0, n, color, h=(60, 160), x0=0, x1=W):
    out = []
    for _ in range(n):
        x = rnd.randint(x0, x1); hh = rnd.randint(*h); lean = rnd.randint(-20, 20)
        out.append(f'<path d="M{x} {y0} q{lean / 3} {-hh / 2} {lean} {-hh}" stroke="{color}" stroke-width="4" fill="none" stroke-linecap="round"/>')
        if rnd.random() < 0.25:
            out.append(f'<ellipse cx="{x + lean}" cy="{y0 - hh}" rx="5" ry="16" fill="{color}" transform="rotate({lean} {x + lean} {y0 - hh})"/>')
    return "".join(out)


def cottage(x, base, win="#ffb54a", porch=True):
    """Small cottage silhouette, door on the right side with a porch light."""
    g = (f'<g fill="#07070c">'
         f'<polygon points="{x},{base} {x},{base - 230} {x + 190},{base - 360} {x + 380},{base - 230} {x + 380},{base}"/>'
         f'<rect x="{x + 270}" y="{base - 380}" width="40" height="90"/>'
         f'<polygon points="{x + 380},{base} {x + 380},{base - 150} {x + 520},{base - 150} {x + 520},{base}"/>'
         f'<polygon points="{x + 360},{base - 140} {x + 450},{base - 200} {x + 540},{base - 140}"/></g>'
         + lit_window(x + 70, base - 190, 70, 84, win) + lit_window(x + 230, base - 190, 70, 84, win))
    if porch:
        g += (f'<rect x="{x + 420}" y="{base - 120}" width="60" height="120" fill="#1a120c"/>'
              + glow(x + 500, base - 135, 50, "#ffcf7a", 0.7) + f'<circle cx="{x + 500}" cy="{base - 135}" r="9" fill="#fff1c8"/>')
    return g


def clothesline(x0, x1, y, sag=30):
    return (f'<rect x="{x0 - 8}" y="{y - 20}" width="16" height="{1080 - y}" fill="#0a0a10"/><rect x="{x0 - 40}" y="{y - 20}" width="80" height="12" fill="#0a0a10"/>'
            f'<rect x="{x1 - 8}" y="{y - 20}" width="16" height="{1080 - y}" fill="#0a0a10"/><rect x="{x1 - 40}" y="{y - 20}" width="80" height="12" fill="#0a0a10"/>'
            f'<path d="M{x0} {y - 12} Q{(x0 + x1) / 2} {y - 12 + sag * 2} {x1} {y - 12}" stroke="#2a2a33" stroke-width="3" fill="none"/>')


def line_y(x, x0, x1, y, sag=30):
    t = (x - x0) / (x1 - x0)
    return y - 12 + 2 * sag * 2 * t * (1 - t) / 1  # quadratic bezier approx


# S1 — cottage by the marsh at night, clothesline in the yard
s1 = f'''
<rect width="{W}" height="{H}" fill="url(#sky1)"/>
{stars(150, 560)}
{moon(1300, 230, 90)}
<path d="M0 700 C400 680 800 690 1200 700 C1500 708 1700 690 1920 700 L1920 1080 L0 1080Z" fill="#141a26"/>
<rect x="0" y="760" width="{W}" height="90" fill="#2a3348" opacity="0.6"/>
<ellipse cx="1300" cy="800" rx="160" ry="10" fill="#f1e9d3" opacity="0.35" filter="url(#blur8)"/>
{reeds(780, 160, "#0e1320", (40, 120))}
<path d="M0 820 C500 800 1200 810 1920 815 L1920 1080 L0 1080Z" fill="#0d1019"/>
{cottage(470, 830)}
{clothesline(1040, 1380, 640, 18)}
{sheet(1065, 640, 90, 150, 0.15)}{sheet(1170, 648, 90, 150, 0.2)}{sheet(1275, 640, 90, 150, 0.15)}
{reeds(1080, 220, "#06080e", (60, 200))}
{fog(800, "#9fa8c0", 0.16)}
'''
save("s1", svg(s1, SHEET_DEFS + sky("sky1", "#04050c", "#141a30", "#2c2e48")))

# S2 — dusk: four white sheets bright on the line
s2 = f'''
<rect width="{W}" height="{H}" fill="url(#sky2)"/>
<circle cx="1500" cy="640" r="260" fill="#ff9a5a" opacity="0.25" filter="url(#blur60)"/>
<circle cx="1500" cy="660" r="70" fill="#ffc98a" opacity="0.9"/>
<path d="M0 690 C500 670 1200 680 1920 690 L1920 1080 L0 1080Z" fill="#1d1a26"/>
{reeds(700, 140, "#14121c", (40, 110))}
<path d="M0 780 C500 760 1300 770 1920 775 L1920 1080 L0 1080Z" fill="#100e16"/>
{clothesline(560, 1360, 330, 30)}
{sheet(590, 350, 170, 330, 0.05)}{sheet(785, 362, 170, 330, 0.08)}{sheet(980, 362, 170, 330, 0.06)}{sheet(1170, 350, 170, 330, 0.04)}
<rect x="590" y="350" width="760" height="340" fill="#ffb27a" opacity="0.08"/>
<g transform="translate(1250 880)"><ellipse cx="0" cy="60" rx="110" ry="34" fill="#2a1f16"/><path d="M-110 0 h220 l-24 80 h-172z" fill="#3a2a1c"/>
<g stroke="#24190f" stroke-width="3">{''.join(f'<line x1="{-100 + i * 25}" y1="4" x2="{-86 + i * 21}" y2="76"/>' for i in range(9))}</g></g>
{reeds(1080, 200, "#07060b", (60, 180))}
'''
save("s2", svg(s2, SHEET_DEFS + sky("sky2", "#141026", "#4a2a44", "#b0604a")))

# S3 — storm: sheets whipping, rain, lightning
rainlines = "".join(f'<line x1="{rnd.randint(-200, W)}" y1="{rnd.randint(-100, H)}" x2="0" y2="0" stroke="#9aa6c4" stroke-width="2" opacity="{rnd.uniform(.15, .4):.2f}"/>' for _ in range(0))
rain = "".join((lambda x, y, l: f'<line x1="{x}" y1="{y}" x2="{x - l * .35:.0f}" y2="{y + l}" stroke="#a9b4d0" stroke-width="2" opacity="{rnd.uniform(.15, .45):.2f}"/>')(rnd.randint(0, W + 200), rnd.randint(-80, H), rnd.randint(40, 90)) for _ in range(380))
s3 = f'''
<rect width="{W}" height="{H}" fill="url(#sky3)"/>
<ellipse cx="700" cy="160" rx="600" ry="160" fill="#3a4466" opacity="0.5" filter="url(#blur60)"/>
<path d="M620 0 L590 120 L640 130 L560 300 L610 300 L540 430" stroke="#e8eeff" stroke-width="5" fill="none"/>
<path d="M620 0 L590 120 L640 130 L560 300 L610 300 L540 430" stroke="#c8d4ff" stroke-width="22" fill="none" opacity="0.4" filter="url(#blur8)"/>
<path d="M0 700 C500 680 1200 690 1920 700 L1920 1080 L0 1080Z" fill="#121624"/>
{reeds(720, 140, "#0b0e18", (40, 120))}
<path d="M0 790 C500 770 1300 780 1920 785 L1920 1080 L0 1080Z" fill="#0b0d15"/>
{clothesline(560, 1360, 330, 26)}
{sheet(590, 344, 170, 300, 1.0, "url(#sheetDim)")}{sheet(785, 354, 170, 300, 1.2, "url(#sheetDim)")}{sheet(980, 354, 170, 300, 0.9, "url(#sheetDim)")}{sheet(1170, 344, 170, 300, 1.1, "url(#sheetDim)")}
<g transform="translate(860 1080)" fill="#040407">
<ellipse cx="0" cy="-330" rx="34" ry="40"/><path d="M-60 0 L-50 -200 C-60 -270 -40 -290 0 -292 C40 -290 60 -270 50 -200 L60 0Z"/>
<path d="M-40 -260 L-140 -330" stroke="#040407" stroke-width="22" stroke-linecap="round"/><path d="M40 -260 L130 -320" stroke="#040407" stroke-width="22" stroke-linecap="round"/>
<path d="M-30 -150 C-60 -230 -170 -320 -190 -350" stroke="#040407" stroke-width="10" fill="none"/>
</g>
{rain}
{reeds(1080, 200, "#05060a", (60, 180))}
'''
save("s3", svg(s3, SHEET_DEFS + sky("sky3", "#05060c", "#1a2036", "#2c3450")))

# S4 — five sheets: the fifth hangs perfectly still
def storm_line(fifth_shade):
    rain2 = "".join((lambda x, y, l: f'<line x1="{x}" y1="{y}" x2="{x - l * .35:.0f}" y2="{y + l}" stroke="#a9b4d0" stroke-width="2" opacity="{rnd.uniform(.12, .35):.2f}"/>')(rnd.randint(0, W + 200), rnd.randint(-80, H), rnd.randint(40, 90)) for _ in range(300))
    return f'''
<rect width="{W}" height="{H}" fill="url(#sky3)"/>
<path d="M0 720 C500 700 1200 710 1920 720 L1920 1080 L0 1080Z" fill="#121624"/>
{reeds(740, 140, "#0b0e18", (40, 120))}
<path d="M0 800 C500 780 1300 790 1920 795 L1920 1080 L0 1080Z" fill="#0b0d15"/>
{clothesline(420, 1560, 330, 22)}
{sheet(450, 344, 160, 300, 1.0, "url(#sheetDim)")}{sheet(640, 350, 160, 300, 1.2, "url(#sheetDim)")}{sheet(830, 352, 160, 300, 0.9, "url(#sheetDim)")}{sheet(1020, 350, 160, 300, 1.1, "url(#sheetDim)")}
{glow(1300, 500, 160, "#c9d2ea", 0.12)}
{still_sheet(1220, 344, 170, 320, "url(#sheetG)", fifth_shade)}
{rain2}
{reeds(1080, 200, "#05060a", (60, 180))}
'''
save("s4", svg(storm_line(0.55), SHEET_DEFS + sky("sky3", "#05060c", "#1a2036", "#2c3450")))

# S5 — close on the fifth sheet, the shape of someone inside
rain5 = "".join((lambda x, y, l: f'<line x1="{x}" y1="{y}" x2="{x - l * .35:.0f}" y2="{y + l}" stroke="#a9b4d0" stroke-width="3" opacity="{rnd.uniform(.12, .35):.2f}"/>')(rnd.randint(0, W + 200), rnd.randint(-80, H), rnd.randint(60, 120)) for _ in range(260))
s5 = f'''
<rect width="{W}" height="{H}" fill="#0a0c14"/>
<g transform="translate(-1250 -560) scale(2.6)">{still_sheet(820, 250, 170, 320, "url(#sheetG)", 1.0)}</g>
<path d="M0 90 Q960 150 1920 90" stroke="#2a2a33" stroke-width="7" fill="none"/>
<g opacity="0.6">{sheet(-60, 100, 380, 900, 1.6, "url(#sheetDim)")}{sheet(1680, 100, 380, 900, 1.4, "url(#sheetDim)")}</g>
<ellipse cx="955" cy="360" rx="160" ry="200" fill="#000" opacity="0.18" filter="url(#blur30)"/>
{rain5}
<rect x="0" y="560" width="1920" height="520" fill="url(#low5)"/>
'''
save("s5", svg(s5, SHEET_DEFS + '<linearGradient id="low5" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05060a" stop-opacity="0"/><stop offset="0.6" stop-color="#05060a" stop-opacity="0.75"/><stop offset="1" stop-color="#05060a" stop-opacity="0.9"/></linearGradient>'))

# S6 — running back to the cottage, porch light in the rain
rain6 = "".join((lambda x, y, l: f'<line x1="{x}" y1="{y}" x2="{x - l * .35:.0f}" y2="{y + l}" stroke="#a9b4d0" stroke-width="2" opacity="{rnd.uniform(.15, .4):.2f}"/>')(rnd.randint(0, W + 200), rnd.randint(-80, H), rnd.randint(40, 90)) for _ in range(340))
s6 = f'''
<rect width="{W}" height="{H}" fill="url(#sky3)"/>
<path d="M0 760 C500 740 1300 750 1920 755 L1920 1080 L0 1080Z" fill="#0d1019"/>
{cottage(560, 820)}
<polygon points="1060,820 960,1080 1240,1080 1100,820" fill="#ffcf7a" opacity="0.08"/>
<g transform="translate(990 1010)" fill="#030305">
<ellipse cx="0" cy="-250" rx="26" ry="30"/>
<path d="M-40 -220 C-50 -160 -40 -110 -30 -90 L-80 0 L-58 6 L0 -80 L30 -10 L60 -6 L25 -100 C35 -140 40 -190 30 -222 Z"/>
<ellipse cx="0" cy="-170" rx="70" ry="44" fill="#cfd4e2" opacity="0.85"/>
<path d="M-60 -160 C-30 -130 40 -130 70 -165" stroke="#8c93a6" stroke-width="5" fill="none"/>
</g>
<g transform="translate(1340 520)" opacity="0.9">{still_sheet(0, 0, 70, 130, "url(#sheetDim)", 0.8)}</g>
<path d="M1300 520 Q1430 528 1560 520" stroke="#2a2a33" stroke-width="2" fill="none"/>
{rain6}
{reeds(1080, 220, "#05060a", (60, 200))}
{fog(860, "#9fa8c0", 0.12)}
'''
save("s6", svg(s6, SHEET_DEFS + sky("sky3", "#05060c", "#1a2036", "#2c3450")))

# S7 — inside: the aunt at the back door, porch light off
s7 = f'''
<rect width="{W}" height="{H}" fill="#120d0b"/>
<rect x="0" y="0" width="{W}" height="760" fill="url(#wall7)"/>
<g stroke="#1c1411" stroke-width="3" opacity="0.6">{''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="760"/>' for x in range(40, 1920, 80))}</g>
<rect x="0" y="760" width="{W}" height="320" fill="#1d1410"/>
<rect x="760" y="200" width="380" height="560" fill="#2a1c14"/>
<rect x="800" y="240" width="300" height="200" fill="#0b0e18"/>
<g stroke="#7c86a4" stroke-width="2" opacity="0.35">{''.join(f'<line x1="{x}" y1="{y}" x2="{x - 6}" y2="{y + 22}"/>' for x, y in [(rnd.randint(805, 1095), rnd.randint(245, 420)) for _ in range(40)])}</g>
<line x1="950" y1="240" x2="950" y2="440" stroke="#2a1c14" stroke-width="10"/><line x1="800" y1="340" x2="1100" y2="340" stroke="#2a1c14" stroke-width="10"/>
<rect x="1060" y="520" width="44" height="22" rx="4" fill="#a7853f"/>
<circle cx="1070" cy="580" r="10" fill="#a7853f"/>
<rect x="1150" y="400" width="40" height="60" rx="6" fill="#2a2018"/><rect x="1162" y="440" width="16" height="10" fill="#0a0806"/>
<g transform="translate(1260 760)" fill="#050404">
<ellipse cx="0" cy="-470" rx="44" ry="54"/><path d="M-40 -520 C-30 -560 40 -560 50 -510 C70 -540 30 -575 0 -570 C-40 -568 -60 -540 -40 -520Z"/>
<path d="M-80 0 L-70 -260 C-90 -360 -60 -405 0 -410 C60 -405 90 -360 70 -260 L90 0Z"/>
<path d="M-60 -360 C-120 -330 -170 -260 -200 -235" stroke="#050404" stroke-width="28" stroke-linecap="round" fill="none"/>
</g>
<circle cx="400" cy="300" r="22" fill="#ffd08a"/>{glow(400, 300, 220, "#ffb54a", 0.25)}
<path d="M380 200 L420 200 L440 280 L360 280Z" fill="#3a2a1c"/>
<polygon points="360,280 440,280 900,1080 -200,1080" fill="#ffb54a" opacity="0.05"/>
'''
save("s7", svg(s7, '''<linearGradient id="wall7" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3a2618"/><stop offset="1" stop-color="#160f0c"/></linearGradient>'''))

# S8 — the bundle of sheets in my arms; s8b: the fifth on top, warm
def bundle(extra=""):
    folds = "".join(f'<path d="M{x0} {y} C{x0 + 140} {y - 30} {x0 + 360} {y + 30} {x0 + 560} {y - 10}" stroke="#7c849a" stroke-width="5" fill="none" opacity="0.6"/>' for x0, y in [(690, 600), (680, 660), (700, 720), (690, 780)])
    return f'''
<rect width="{W}" height="{H}" fill="#0f0b0a"/>
{glow(960, 200, 420, "#ffb54a", 0.18)}
<rect x="0" y="880" width="{W}" height="200" fill="#1c130e"/>
<path d="M600 560 C640 470 1280 460 1320 560 C1360 700 1340 840 1280 880 C1100 940 820 940 640 880 C580 840 560 700 600 560Z" fill="url(#sheetG)"/>
{folds}
<g fill="#2a1a12"><path d="M520 700 C580 640 660 660 700 720 L680 900 L520 900Z"/><path d="M1400 700 C1340 640 1260 660 1220 720 L1240 900 L1400 900Z"/>
{''.join(f'<rect x="{x}" y="{y}" width="70" height="26" rx="13"/>' for x, y in [(650, 700), (660, 740), (655, 780), (1200, 700), (1190, 740), (1195, 780)])}</g>
{extra}
'''
save("s8", svg(bundle(), SHEET_DEFS))
warm = '''
<ellipse cx="960" cy="560" rx="240" ry="70" fill="#ff5a3a" opacity="0.32" filter="url(#blur30)"/>
<path d="M760 560 C820 520 1100 520 1160 560" stroke="#7a3a32" stroke-width="4" fill="none" opacity="0.5"/>
<ellipse cx="930" cy="545" rx="70" ry="34" fill="#50242a" opacity="0.35" filter="url(#blur8)"/>
<ellipse cx="1010" cy="545" rx="38" ry="30" fill="#ffe8e0" opacity="0.4" filter="url(#blur8)"/>
<path d="M840 560 C900 600 1020 600 1080 560" stroke="#50242a" stroke-width="10" fill="none" opacity="0.3" filter="url(#blur8)"/>
'''
save("s8b", svg(bundle(warm), SHEET_DEFS))
print("ok")
