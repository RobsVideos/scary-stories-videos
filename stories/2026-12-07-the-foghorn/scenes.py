"""Scenes for The Foghorn."""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *
import math

SEA_DEF = ('<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a2236"/>'
           '<stop offset="1" stop-color="#05070d"/></linearGradient>')


def waves(y0, y1, n, color, op=0.5):
    out = []
    for _ in range(n):
        x = rnd.randint(-50, W); y = rnd.randint(y0, y1); w = rnd.randint(40, 160) * (0.4 + (y - y0) / max(1, y1 - y0))
        out.append(f'<path d="M{x} {y} q{w/2:.0f} -8 {w:.0f} 0" stroke="{color}" stroke-width="3" fill="none" opacity="{op*rnd.uniform(.4,1):.2f}" stroke-linecap="round"/>')
    return "".join(out)


def rocks(y, color, pts):
    p = " ".join(f"{x},{yy}" for x, yy in pts)
    return f'<polygon points="{pts[0][0]},{y} {p} {pts[-1][0]},{y}" fill="{color}"/>'


def lighthouse(cx, base, h=520, lamp_on=True, beam=True, beam_dir=1):
    """Tapered tower with stripes, gallery, lamp room."""
    tw_b, tw_t = h * 0.13, h * 0.085
    top = base - h
    out = []
    if beam and lamp_on:
        ly = top - 40
        far = cx + beam_dir * 1500
        out.append(f'<polygon points="{cx},{ly-12} {far},{ly-200} {far},{ly+160} {cx},{ly+12}" fill="#fff2c4" opacity="0.13"/>')
        out.append(f'<polygon points="{cx},{ly-8} {far},{ly-120} {far},{ly+80} {cx},{ly+8}" fill="#fff2c4" opacity="0.12" filter="url(#blur30)"/>')
    out.append(f'<polygon points="{cx-tw_b:.0f},{base} {cx-tw_t:.0f},{top} {cx+tw_t:.0f},{top} {cx+tw_b:.0f},{base}" fill="#0d0f17"/>')
    for i, f in enumerate((0.2, 0.5, 0.8)):
        y1 = base - h * f; y2 = y1 - h * 0.12
        w1 = tw_b - (tw_b - tw_t) * f; w2 = tw_b - (tw_b - tw_t) * (f + 0.12)
        out.append(f'<polygon points="{cx-w1:.0f},{y1:.0f} {cx-w2:.0f},{y2:.0f} {cx+w2:.0f},{y2:.0f} {cx+w1:.0f},{y1:.0f}" fill="#3a1418" opacity="0.8"/>')
    # small windows
    for f in (0.35, 0.65):
        y = base - h * f
        out.append(f'<rect x="{cx-6}" y="{y:.0f}" width="12" height="22" fill="#161a26"/>')
    # gallery
    out.append(f'<rect x="{cx-tw_t-26:.0f}" y="{top-8:.0f}" width="{2*tw_t+52:.0f}" height="12" fill="#08090e"/>')
    for k in range(9):
        x = cx - tw_t - 22 + k * (2 * tw_t + 44) / 8
        out.append(f'<rect x="{x:.0f}" y="{top-34:.0f}" width="3" height="28" fill="#08090e"/>')
    out.append(f'<rect x="{cx-tw_t-24:.0f}" y="{top-36:.0f}" width="{2*tw_t+48:.0f}" height="4" fill="#08090e"/>')
    # lamp room
    lc = "#ffe9a6" if lamp_on else "#1a1f2c"
    out.append(f'<rect x="{cx-tw_t*0.7:.0f}" y="{top-74:.0f}" width="{tw_t*1.4:.0f}" height="66" fill="{lc}"/>')
    if lamp_on:
        out.append(glow(cx, top - 42, 90, "#ffdf8a", 0.8))
        out.append(f'<rect x="{cx-tw_t*0.7:.0f}" y="{top-74:.0f}" width="{tw_t*1.4:.0f}" height="66" fill="#fff6d6"/>')
    for k in range(1, 4):
        x = cx - tw_t * 0.7 + k * tw_t * 1.4 / 4
        out.append(f'<rect x="{x-2:.0f}" y="{top-74:.0f}" width="4" height="66" fill="#08090e"/>')
    out.append(f'<polygon points="{cx-tw_t*0.9:.0f},{top-72:.0f} {cx},{top-118:.0f} {cx+tw_t*0.9:.0f},{top-72:.0f}" fill="#08090e"/>')
    out.append(f'<rect x="{cx-2}" y="{top-140:.0f}" width="4" height="24" fill="#08090e"/>')
    # keeper's cottage
    out.append(f'<g fill="#0a0c13"><rect x="{cx+tw_b-10:.0f}" y="{base-90}" width="170" height="90"/>'
               f'<polygon points="{cx+tw_b-22:.0f},{base-88} {cx+tw_b+75:.0f},{base-140} {cx+tw_b+172:.0f},{base-88}"/></g>')
    out.append(lit_window(cx + tw_b + 40, base - 70, 40, 36, "#ffb54a", "#0a0c13"))
    return "".join(out)


# S1 — the lighthouse on Gull Rock
save("s1", svg(f'''
<rect width="{W}" height="{H}" fill="url(#sk1)"/>{stars(200, 560)}
{moon(420, 170, 60)}
<rect x="0" y="640" width="{W}" height="440" fill="url(#sea)"/>
{waves(650, 1060, 160, "#8a9ab8", 0.35)}
<ellipse cx="420" cy="700" rx="40" ry="300" fill="#f1e9d3" opacity="0.06" filter="url(#blur30)"/>
{rocks(1080, "#0b0d14", [(560,1080),(600,820),(700,760),(820,740),(960,730),(1100,745),(1240,770),(1330,830),(1380,1080)])}
{rocks(1080, "#07080d", [(300,1080),(380,960),(520,920),(640,950),(700,1080)])}
{lighthouse(960, 760, 520)}
{fog(760, "#aab3c8", 0.12, 60)}
<path d="M560 840 q40 -20 80 0 M1240 800 q40 -18 80 4" stroke="#c9d3e6" stroke-width="5" fill="none" opacity="0.35"/>
''', sky("sk1", "#03050c", "#111a30", "#2a3550") + SEA_DEF))

# S2 — the painted rule inside the lamp room door
rivets = "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#2a2e38"/>' for x in (720, 1200) for y in range(220, 900, 80))
save("s2", svg(f'''
<rect width="{W}" height="{H}" fill="#0a0b10"/>
<rect x="600" y="140" width="720" height="900" fill="#20252f"/>
<rect x="660" y="180" width="600" height="840" fill="#2d333f" stroke="#151820" stroke-width="10"/>
{rivets}
<rect x="1190" y="720" width="36" height="64" rx="8" fill="#5a4a2a"/>
<path d="M700 330 h520 v320 h-520z" fill="#3a404c" opacity="0.6"/>
<text x="960" y="420" text-anchor="middle" font-family="{SERIF}" font-size="46" fill="#d9d2bf" opacity="0.9">IN FOG, SOUND</text>
<text x="960" y="490" text-anchor="middle" font-family="{SERIF}" font-size="46" fill="#d9d2bf" opacity="0.9">THE HORN.</text>
<text x="960" y="590" text-anchor="middle" font-family="{SERIF}" font-size="46" fill="#c23a32">IF IT ANSWERS,</text>
<text x="960" y="650" text-anchor="middle" font-family="{SERIF}" font-size="46" fill="#c23a32">STOP.</text>
<path d="M760 700 l10 40 M1130 690 l-6 50 M820 380 l4 20" stroke="#5a1814" stroke-width="3" opacity="0.6"/>
{glow(420, 300, 260, "#ffcf7a", 0.25)}
<path d="M0 1000 L1920 1000 L1920 1080 L0 1080Z" fill="#06070a"/>
{"".join(f'<line x1="{x}" y1="1000" x2="{x-40}" y2="1080" stroke="#14161d" stroke-width="4"/>' for x in range(0, 1960, 80))}
'''))

# S3 — thick fog swallowing the gallery
rail = "".join(f'<rect x="{x}" y="640" width="10" height="200" fill="#0c0e15"/>' for x in range(500, 1440, 90))
save("s3", svg(f'''
<rect width="{W}" height="{H}" fill="url(#sk3)"/>
{glow(960, 450, 420, "#d8deea", 0.25)}
<rect x="440" y="630" width="1040" height="18" fill="#0c0e15"/>
<rect x="440" y="740" width="1040" height="8" fill="#0c0e15" opacity="0.8"/>
{rail}
<rect x="0" y="840" width="{W}" height="240" fill="#090b11"/>
{"".join(f'<line x1="{x}" y1="840" x2="{x+60}" y2="1080" stroke="#141822" stroke-width="5"/>' for x in range(-100, 1960, 110))}
<ellipse cx="760" cy="560" rx="900" ry="200" fill="#c7cedb" opacity="0.35" filter="url(#blur60)"/>
<ellipse cx="1200" cy="700" rx="900" ry="180" fill="#c7cedb" opacity="0.3" filter="url(#blur60)"/>
<ellipse cx="960" cy="820" rx="1100" ry="140" fill="#b8c0cf" opacity="0.25" filter="url(#blur60)"/>
<rect x="0" y="0" width="{W}" height="{H}" fill="#aab3c4" opacity="0.08"/>
''', sky("sk3", "#2b3140", "#4a5263", "#3a4150")))

# S4 — pulling the horn cord on the gallery
arcs = "".join(f'<path d="M{1180+i*90} {440-i*60} q{70+i*20} {130+i*60} 0 {260+i*120}" stroke="#e6e9f0" stroke-width="{6-i}" fill="none" opacity="{0.35-i*0.06:.2f}"/>' for i in range(4))
save("s4", svg(f'''
<rect width="{W}" height="{H}" fill="url(#sk4)"/>
{fog(500, "#c7cedb", 0.3, 300)}
<rect x="0" y="760" width="{W}" height="320" fill="#090b11"/>
<rect x="300" y="740" width="1320" height="20" fill="#0c0e15"/>
<g fill="#16191f" stroke="#2a2e36" stroke-width="4">
<path d="M820 520 L1160 400 L1180 400 L1180 680 L1160 680 L820 560 Z"/>
<rect x="760" y="510" width="80" height="60" rx="10"/>
</g>
<ellipse cx="1170" cy="540" rx="22" ry="140" fill="#05060a" stroke="#3a3f4a" stroke-width="6"/>
<rect x="880" y="570" width="22" height="180" fill="#0c0e15"/>
<path d="M800 560 L796 700" stroke="#8c7a55" stroke-width="6" fill="none"/><circle cx="796" cy="706" r="10" fill="#8c7a55"/>
<path d="M520 1080 C560 900 640 760 760 640" stroke="#07080c" stroke-width="70" fill="none" stroke-linecap="round"/>
<path d="M520 1080 C560 900 640 760 760 640" stroke="#07080c" stroke-width="90" fill="none" stroke-linecap="butt" opacity="0.9" transform="translate(-30 60)"/>
<g fill="#07080c"><ellipse cx="790" cy="630" rx="42" ry="34"/>
<rect x="770" y="580" width="16" height="50" rx="8"/><rect x="788" y="575" width="16" height="55" rx="8"/><rect x="806" y="582" width="15" height="48" rx="7"/></g>
{arcs}
{glow(400, 300, 200, "#ffdf8a", 0.2)}
''', sky("sk4", "#2a3040", "#3c4454", "#2a303c")))

# S5 — something out in the fog, answering
save("s5", svg(f'''
<rect width="{W}" height="{H}" fill="url(#sk5)"/>
<rect x="0" y="640" width="{W}" height="440" fill="url(#sea)"/>
{waves(650, 1060, 120, "#7d8aa3", 0.25)}
<path d="M560 680 C600 430 740 300 900 280 C1060 270 1220 360 1320 520 C1360 590 1380 640 1400 680 Z" fill="#0a0c12" opacity="0.75" filter="url(#blur8)"/>
<path d="M640 680 C690 480 790 380 920 370 C1040 365 1160 440 1240 560 L1270 680 Z" fill="#06070b" opacity="0.85" filter="url(#blur8)"/>
{eyes(960, 470, 120, 9, "#e8e2c8")}
<ellipse cx="960" cy="690" rx="520" ry="26" fill="#c7cedb" opacity="0.25" filter="url(#blur30)"/>
<ellipse cx="960" cy="520" rx="1100" ry="260" fill="#aab3c4" opacity="0.3" filter="url(#blur60)"/>
<ellipse cx="960" cy="760" rx="1200" ry="120" fill="#aab3c4" opacity="0.25" filter="url(#blur60)"/>
''', sky("sk5", "#1e2432", "#353d4e", "#283040") + SEA_DEF))

# S6 — lamp off, sitting on the cold iron floor
lens = "".join(f'<ellipse cx="960" cy="{380+k*36}" rx="{150-abs(k-3)*14}" ry="10" fill="none" stroke="#3a4152" stroke-width="5"/>' for k in range(7))
save("s6", svg(f'''
<rect width="{W}" height="{H}" fill="#07080c"/>
{"".join(f'<rect x="{x}" y="150" width="200" height="560" fill="#2a3140" opacity="0.55"/>' for x in (300, 560, 1160, 1420))}
{"".join(f'<rect x="{x}" y="150" width="14" height="560" fill="#05060a"/>' for x in (290, 550, 810, 1150, 1410, 1620))}
<ellipse cx="960" cy="420" rx="1000" ry="260" fill="#aab3c4" opacity="0.1" filter="url(#blur60)"/>
<path d="M800 300 Q960 240 1120 300 L1140 640 Q960 690 780 640 Z" fill="#11141c" stroke="#2b3140" stroke-width="6"/>
{lens}
<rect x="900" y="640" width="120" height="70" fill="#0c0e14"/>
<rect x="0" y="710" width="{W}" height="370" fill="#0b0d12"/>
{"".join(f'<line x1="{960+(x-960)*0.3:.0f}" y1="710" x2="{x}" y2="1080" stroke="#161a22" stroke-width="4"/>' for x in range(-600, 2600, 160))}
<g fill="#040507">
<ellipse cx="560" cy="640" rx="44" ry="52"/>
<path d="M470 1080 C470 840 500 720 560 700 C640 700 680 800 700 900 L760 920 C800 930 800 980 760 990 L640 990 L640 1080Z"/>
<path d="M600 760 C680 800 720 860 740 900" stroke="#040507" stroke-width="40" fill="none" stroke-linecap="round"/>
</g>
<path d="M520 600 q40 -30 80 0" stroke="#040507" stroke-width="12" fill="none"/>
'''))

# S7 — wet footsteps climbing the spiral stairs (looking down)
steps = []
for i in range(22):
    a = i * 0.55
    r = 420 - i * 15
    x = 960 + r * math.cos(a); y = 560 + r * 0.55 * math.sin(a)
    x2 = 960 + (r - 120) * math.cos(a); y2 = 560 + (r - 120) * 0.55 * math.sin(a)
    shade = 40 - i
    steps.append(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="#{max(10,shade):02x}{max(12,shade+3):02x}{max(16,shade+10):02x}" stroke-width="{max(6, 34 - i):.0f}" stroke-linecap="round"/>')
prints = []
for i in range(3, 18, 2):
    a = i * 0.55 + 0.2
    r = 420 - i * 15 - 60
    x = 960 + r * math.cos(a); y = 560 + r * 0.55 * math.sin(a)
    s = max(0.35, 1.2 - i * 0.05)
    prints.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{14*s:.0f}" ry="{22*s:.0f}" fill="#8fb4cf" opacity="0.85" transform="rotate({math.degrees(a)+90:.0f} {x:.0f} {y:.0f})"/>')
save("s7", svg(f'''
<rect width="{W}" height="{H}" fill="#05060a"/>
<ellipse cx="960" cy="560" rx="560" ry="340" fill="#121722"/>
<ellipse cx="960" cy="560" rx="300" ry="170" fill="#080a10"/>
<ellipse cx="960" cy="560" rx="80" ry="46" fill="#020306"/>
{"".join(steps)}
<circle cx="960" cy="560" r="22" fill="#1d2230"/>
{"".join(prints)}
<ellipse cx="960" cy="560" rx="60" ry="34" fill="#3d6b7a" opacity="0.35" filter="url(#blur8)"/>
<path d="M410 560 C410 300 1510 300 1510 560" stroke="#2a3040" stroke-width="8" fill="none"/>
<path d="M440 560 C440 330 1480 330 1480 560" stroke="#1a1e28" stroke-width="5" fill="none"/>
'''))

# S8 — just outside the lamp room door
def door(shadow=False):
    sh = ('<g fill="#020304"><ellipse cx="900" cy="968" rx="44" ry="10"/><ellipse cx="1020" cy="968" rx="44" ry="10"/></g>'
          '<rect x="760" y="955" width="400" height="16" fill="#020304" opacity="0.9"/>') if shadow else ''
    win = ('<rect x="880" y="300" width="160" height="200" fill="#1a2030"/>'
           + (f'<g>{figure(960, 560, 300, "#030407")}</g><path d="M920 318 l80 0 l-12 -20 l-56 0z" fill="#030407"/>' if shadow else '')
           + '<rect x="880" y="300" width="160" height="200" fill="none" stroke="#11141b" stroke-width="12"/>'
           '<line x1="960" y1="300" x2="960" y2="500" stroke="#11141b" stroke-width="6"/>')
    return f'''
<rect width="{W}" height="{H}" fill="#07080c"/>
<rect x="680" y="200" width="560" height="780" fill="#242a35"/>
<rect x="720" y="230" width="480" height="740" fill="#2e3542" stroke="#161a22" stroke-width="8"/>
{win}
<rect x="1140" y="600" width="34" height="60" rx="6" fill="#5a4a2a"/>
<rect x="720" y="960" width="480" height="14" fill="#c8d0e0" opacity="0.6"/>
{glow(960, 968, 140, "#cfd8e8", 0.4)}
{sh}
<path d="M780 980 C790 1010 760 1040 770 1080 M1130 980 C1120 1020 1150 1050 1140 1080" stroke="#3a5a70" stroke-width="10" fill="none" opacity="0.5"/>
<rect x="0" y="980" width="{W}" height="100" fill="#0b0d12"/>
<ellipse cx="960" cy="1010" rx="300" ry="30" fill="#3a5a70" opacity="0.3" filter="url(#blur8)"/>
'''
save("s8", svg(door(False)))
save("s8b", svg(door(True)))
