"""The Call Light — scenes. Run inside this folder: python3 scenes.py"""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *
import random
r = random.Random(23)

def person(cx, base, h, color="#050407"):
    s = h / 100
    return (f'<g fill="{color}"><circle cx="{cx}" cy="{base - 90*s:.0f}" r="{8*s:.0f}"/>'
            f'<path d="M{cx-14*s:.0f} {base} L{cx-12*s:.0f} {base-50*s:.0f} C{cx-16*s:.0f} {base-72*s:.0f} {cx-12*s:.0f} {base-80*s:.0f} {cx:.0f} {base-81*s:.0f} '
            f'C{cx+12*s:.0f} {base-80*s:.0f} {cx+16*s:.0f} {base-72*s:.0f} {cx+12*s:.0f} {base-50*s:.0f} L{cx+14*s:.0f} {base} Z"/></g>')

def snowfall(n, op=0.6):
    return "".join(f'<circle cx="{r.randint(0,W)}" cy="{r.randint(0,H)}" r="{r.choice([1.5,2,2.5,3.5])}" fill="#e8ecf8" opacity="{r.uniform(.2,op):.2f}"/>' for _ in range(n))

def board(x, y, scale, lit=None, numbers=True):
    """Call board: 2 rows x 11 lights. lit = room number lit red."""
    w, h = 760*scale, 230*scale
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{14*scale}" fill="#1b1d1f" stroke="#4a4d50" stroke-width="{5*scale}"/>',
           f'<rect x="{x+12*scale}" y="{y+12*scale}" width="{w-24*scale}" height="{h-24*scale}" rx="{8*scale}" fill="#101113"/>']
    for i in range(22):
        row, col = divmod(i, 11)
        cx = x + (50 + col*66)*scale; cy = y + (75 + row*95)*scale
        n = i + 1
        if n == lit:
            out.append(f'<circle cx="{cx}" cy="{cy}" r="{38*scale}" fill="#ff2a1f" opacity="0.7" filter="url(#blur30)"/>')
            out.append(f'<circle cx="{cx}" cy="{cy}" r="{18*scale}" fill="#ff3b2f"/><circle cx="{cx-5*scale}" cy="{cy-5*scale}" r="{6*scale}" fill="#ffb3a8"/>')
        else:
            out.append(f'<circle cx="{cx}" cy="{cy}" r="{18*scale}" fill="#3a1614"/><circle cx="{cx-5*scale}" cy="{cy-5*scale}" r="{5*scale}" fill="#5a2a26" opacity=".6"/>')
        if numbers:
            col_ = "#ff8a80" if n == lit else "#8a8d90"
            out.append(f'<text x="{cx}" y="{cy+42*scale}" text-anchor="middle" font-family="{SANS}" font-size="{20*scale}" fill="{col_}" font-weight="bold">{n}</text>')
    return "".join(out)

def clock(cx, cy, rr, hh=3, mm=0):
    import math
    ah = math.radians((hh % 12)*30 + mm*0.5 - 90); am = math.radians(mm*6 - 90)
    ticks = "".join(f'<line x1="{cx+math.cos(math.radians(a))*rr*.82:.0f}" y1="{cy+math.sin(math.radians(a))*rr*.82:.0f}" x2="{cx+math.cos(math.radians(a))*rr*.95:.0f}" y2="{cy+math.sin(math.radians(a))*rr*.95:.0f}" stroke="#222" stroke-width="5"/>' for a in range(0, 360, 30))
    return (f'<circle cx="{cx}" cy="{cy}" r="{rr+10}" fill="#1a1a1c"/><circle cx="{cx}" cy="{cy}" r="{rr}" fill="#c9c6b8"/>{ticks}'
            f'<line x1="{cx}" y1="{cy}" x2="{cx+math.cos(ah)*rr*.5:.0f}" y2="{cy+math.sin(ah)*rr*.5:.0f}" stroke="#111" stroke-width="9" stroke-linecap="round"/>'
            f'<line x1="{cx}" y1="{cy}" x2="{cx+math.cos(am)*rr*.78:.0f}" y2="{cy+math.sin(am)*rr*.78:.0f}" stroke="#111" stroke-width="5" stroke-linecap="round"/>'
            f'<circle cx="{cx}" cy="{cy}" r="7" fill="#111"/>')

def hallway(light="#9fd0c0", lightop=0.35, end_open=False, end_glow=None, extra="", ceiling_lights=True, wall_c=("#25302d", "#121816")):
    """One-point hallway, vanishing to a door at the end (room nine)."""
    vx, vy = 960, 470
    doors = []
    for i, t in enumerate([0.15, 0.38, 0.58, 0.74]):
        # left wall doors
        xL = t*760; xL2 = xL + (760-xL)*0.28*(1-t*0.5)
        def yL(x, top=True): return (0 + (300)*x/760) if top else (1080 - 420*x/760)
        fy1 = lambda x: 300*x/760 + (1-x/760)*260
        doors.append(f'<polygon points="{xL:.0f},{fy1(xL):.0f} {xL2:.0f},{fy1(xL2):.0f} {xL2:.0f},{1080-420*xL2/760:.0f} {xL:.0f},{1080-420*xL/760:.0f}" fill="#0c100f" stroke="#2f3a36" stroke-width="3"/>')
        xr = 1920 - xL; xr2 = 1920 - xL2
        doors.append(f'<polygon points="{xr:.0f},{fy1(xL):.0f} {xr2:.0f},{fy1(xL2):.0f} {xr2:.0f},{1080-420*xL2/760:.0f} {xr:.0f},{1080-420*xL/760:.0f}" fill="#0c100f" stroke="#2f3a36" stroke-width="3"/>')
    rails = ('<line x1="0" y1="760" x2="760" y2="620" stroke="#3a4642" stroke-width="10"/>'
             '<line x1="1920" y1="760" x2="1160" y2="620" stroke="#3a4642" stroke-width="10"/>')
    cl = ""
    if ceiling_lights:
        for t in [0.2, 0.5, 0.75]:
            y = 300*t; hw = 380*(1-t) + 60
            cl += f'<rect x="{960-hw/2:.0f}" y="{y+20:.0f}" width="{hw:.0f}" height="{30*(1-t)+8:.0f}" fill="{light}" opacity="{lightop+0.3}"/>'
            cl += f'<ellipse cx="960" cy="{y+40:.0f}" rx="{hw:.0f}" ry="{60*(1-t)+20:.0f}" fill="{light}" opacity="{lightop*0.6}" filter="url(#blur30)"/>'
    end = ('<rect x="880" y="330" width="160" height="330" fill="#050606"/>' if end_open else
           '<rect x="880" y="330" width="160" height="330" fill="#1a2220" stroke="#3a4642" stroke-width="5"/><circle cx="1020" cy="500" r="7" fill="#8a8466"/>')
    eg = f'<ellipse cx="960" cy="500" rx="260" ry="220" fill="{end_glow}" opacity="0.25" filter="url(#blur60)"/>' if end_glow else ""
    tiles = "".join(f'<line x1="960" y1="660" x2="{x}" y2="1080" stroke="#1d2422" stroke-width="2"/>' for x in range(-800, 2800, 200))
    return f'''
<rect width="{W}" height="{H}" fill="#0a0d0c"/>
<polygon points="0,0 760,300 760,660 0,1080" fill="url(#wL)"/>
<polygon points="1920,0 1160,300 1160,660 1920,1080" fill="url(#wR)"/>
<polygon points="0,0 1920,0 1160,300 760,300" fill="#0d1110"/>
<polygon points="0,1080 760,660 1160,660 1920,1080" fill="#1a201e"/>
<g clip-path="url(#fl)">{tiles}</g>
<rect x="760" y="300" width="400" height="360" fill="#18201e"/>
{eg}{end}
<text x="960" y="318" text-anchor="middle" font-family="{SANS}" font-size="16" fill="#7c8a84">9</text>
{"".join(doors)}{rails}{cl}
<polygon points="760,660 1160,660 1500,1080 420,1080" fill="{light}" opacity="0.05"/>
{extra}'''

HALL_DEFS = '''<linearGradient id="wL" x1="0" x2="1"><stop offset="0" stop-color="#2a3633"/><stop offset="1" stop-color="#141a18"/></linearGradient>
<linearGradient id="wR" x1="1" x2="0"><stop offset="0" stop-color="#2a3633"/><stop offset="1" stop-color="#141a18"/></linearGradient>
<clipPath id="fl"><polygon points="0,1080 760,660 1160,660 1920,1080"/></clipPath>'''

# S1 — nursing home exterior in snow
wins = "".join(lit_window(x, 560, 70, 80, "#ffbf66" if i % 3 else "#3a4a5a") for i, x in enumerate(range(560, 1400, 120)))
s1 = f'''
<rect width="{W}" height="{H}" fill="url(#sk1)"/>
{stars(120, 500)}{moon(1380, 200, 80)}
<path d="M0 760 C400 730 1400 740 1920 750 L1920 1080 L0 1080Z" fill="#1c2236"/>
{dead_tree(320, 770, 380)}{dead_tree(1640, 770, 330)}
<g fill="#0a0b12">
<rect x="500" y="520" width="960" height="250"/>
<polygon points="470,530 980,440 1490,530"/>
<rect x="880" y="610" width="160" height="160"/>
<polygon points="850,615 960,560 1070,615"/>
<rect x="1240" y="420" width="30" height="80"/>
</g>
<path d="M470 530 L980 440 L1490 530 L1490 540 L980 452 L470 540Z" fill="#c8d0e6" opacity=".7"/>
{wins}
<rect x="905" y="640" width="110" height="130" fill="#ffd28a"/><rect x="905" y="640" width="110" height="130" fill="#ffd28a" filter="url(#blur30)" opacity=".7"/>
<line x1="960" y1="640" x2="960" y2="770" stroke="#0a0b12" stroke-width="5"/>
<polygon points="905,770 1015,770 1080,1080 840,1080" fill="#ffd28a" opacity=".08"/>
<g><rect x="610" y="800" width="8" height="70" fill="#0a0b12"/><rect x="740" y="800" width="8" height="70" fill="#0a0b12"/>
<rect x="590" y="760" width="180" height="56" rx="4" fill="#1a1f2c" stroke="#5a6078" stroke-width="3"/>
<text x="680" y="783" text-anchor="middle" font-family="{SERIF}" font-size="19" fill="#c9cde0">PINE MEADOW</text>
<text x="680" y="806" text-anchor="middle" font-family="{SANS}" font-size="13" fill="#8a90a8" letter-spacing="2">CARE HOME</text></g>
<path d="M0 860 C500 830 1300 850 1920 840 L1920 1080 L0 1080Z" fill="#2a3148"/>
<path d="M0 860 C500 830 1300 850 1920 840 L1920 850 C1300 860 500 842 0 872Z" fill="#c8d0e6" opacity=".25"/>
{fog(800, op=0.12)}{snowfall(220)}
'''
save("s1", svg(s1, sky("sk1", "#05060f", "#161a33", "#2e3450")))

# S2 — nurses' station, old nurse points at board
s2 = f'''
<rect width="{W}" height="{H}" fill="#151a18"/>
<rect x="0" y="0" width="{W}" height="700" fill="url(#wall2)"/>
{board(580, 200, 1.0, None)}
{clock(1460, 210, 60, 2, 50)}
<rect x="0" y="700" width="{W}" height="380" fill="#0d0f0e"/>
<rect x="300" y="690" width="1320" height="40" fill="#2a2420"/>
<rect x="300" y="730" width="1320" height="350" fill="#1a1512"/>
<g><rect x="1240" y="610" width="12" height="80" fill="#111"/><polygon points="1200,610 1300,610 1270,570 1230,570" fill="#2a2a2a"/>
{glow(1250, 660, 120, "#ffb54a", 0.45)}<ellipse cx="1250" cy="695" rx="120" ry="14" fill="#ffb54a" opacity=".35"/></g>
<rect x="420" y="660" width="140" height="30" fill="#24201c"/><rect x="430" y="650" width="120" height="12" fill="#cfc6b0" opacity=".6"/>
<g fill="#060707">
<circle cx="1010" cy="470" r="34"/>
<ellipse cx="1010" cy="438" rx="44" ry="12"/>
<path d="M950 700 L960 560 C960 515 985 505 1010 505 C1035 505 1060 515 1060 560 L1070 700 Z"/>
<path d="M1000 530 C960 480 900 420 860 345" stroke="#060707" stroke-width="22" stroke-linecap="round" fill="none"/>
<circle cx="858" cy="340" r="12"/>
</g>
<path d="M985 478 L1000 500 M1035 478 L1020 500" stroke="#060707" stroke-width="4"/>
{glow(960, 300, 300, "#9fd0c0", 0.08)}
'''
save("s2", svg(s2, '<linearGradient id="wall2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c2422"/><stop offset="1" stop-color="#2c3532"/></linearGradient>'))

# S3 — board close-up, nine lit, clock 3:00
s3 = f'''
<rect width="{W}" height="{H}" fill="#0b0d0d"/>
<ellipse cx="960" cy="500" rx="900" ry="500" fill="#1d2422" opacity=".8" filter="url(#blur60)"/>
{board(480, 300, 1.25, 9)}
<ellipse cx="960" cy="420" rx="420" ry="300" fill="#ff2a1f" opacity="0.14" filter="url(#blur60)"/>
{clock(1060, 150, 70, 3, 0)}
<rect x="480" y="640" width="950" height="440" fill="#070808"/>
<rect x="480" y="640" width="950" height="12" fill="#ff3b2f" opacity=".12"/>
'''
save("s3", svg(s3))

# S4 — quiet hallway, speaker crackles
spk = '''<g><rect x="1290" y="110" width="150" height="110" rx="10" fill="#1c2220" stroke="#4a5550" stroke-width="4"/>''' + \
      "".join(f'<circle cx="{1310 + c*22}" cy="{130 + rr*22}" r="5" fill="#0a0c0b"/>' for c in range(6) for rr in range(4)) + "</g>"
s4 = hallway(extra=spk + glow(1365, 165, 120, "#9fd0c0", 0.18) + fog(900, "#9fd0c0", 0.06))
save("s4", svg(s4, HALL_DEFS))

# S5 — me at the desk, watching the red light
s5 = f'''
<rect width="{W}" height="{H}" fill="#070808"/>
{board(560, 180, 1.05, 9, numbers=False)}
<ellipse cx="900" cy="360" rx="520" ry="380" fill="#ff2a1f" opacity="0.18" filter="url(#blur60)"/>
<rect x="0" y="760" width="{W}" height="320" fill="#120d0c"/>
<rect x="250" y="740" width="1420" height="30" fill="#2a1a18"/>
<g fill="#030303">
<circle cx="960" cy="560" r="78"/>
<path d="M780 1080 L790 760 C790 690 860 650 960 650 C1060 650 1130 690 1130 760 L1140 1080Z"/>
<rect x="760" y="820" width="400" height="260" rx="30"/>
</g>
<path d="M900 495 C930 480 990 480 1020 495" stroke="#ff3b2f" stroke-width="3" opacity=".5" fill="none"/>
<path d="M884 600 C880 560 890 510 960 486 C1030 510 1040 560 1036 600" stroke="#ff3b2f" stroke-width="3" opacity=".35" fill="none"/>
'''
save("s5", svg(s5))

# S6 — dawn rounds, room nine door open and dark
s6 = hallway(light="#a9c4e6", lightop=0.15, end_open=True, end_glow="#a9c4e6", ceiling_lights=False,
             extra=fog(700, "#a9c4e6", 0.10) + person(560, 1060, 360, "#040506"))
save("s6", svg(s6, HALL_DEFS))

# S7 — the made bed, glasses on the pillow
s7 = f'''
<rect width="{W}" height="{H}" fill="#0e1218"/>
<rect x="0" y="0" width="{W}" height="720" fill="url(#wall7)"/>
<rect x="1150" y="160" width="360" height="380" fill="#3a4c6a"/>
<rect x="1150" y="160" width="360" height="380" fill="#8aa6d6" opacity=".25"/>
<g clip-path="url(#win)">{snowfall(80, 0.8)}</g>
<line x1="1330" y1="160" x2="1330" y2="540" stroke="#0e1218" stroke-width="10"/><line x1="1150" y1="350" x2="1510" y2="350" stroke="#0e1218" stroke-width="10"/>
<rect x="1140" y="150" width="380" height="400" fill="none" stroke="#0a0d12" stroke-width="14"/>
<polygon points="1150,540 1510,540 1700,1080 900,1080" fill="#8aa6d6" opacity=".07"/>
<rect x="0" y="720" width="{W}" height="360" fill="#151a22"/>
<rect x="520" y="380" width="30" height="420" fill="#2a2f38"/><rect x="520" y="370" width="30" height="20" rx="8" fill="#3a404a"/>
<rect x="540" y="560" width="820" height="60" fill="#262c36"/>
<rect x="540" y="600" width="820" height="160" fill="#d7dce6"/>
<path d="M540 600 L1360 600 L1360 640 L540 640Z" fill="#aeb6c6"/>
<path d="M600 560 C600 520 640 510 720 510 L860 510 C920 510 940 530 940 565 L940 600 L600 600Z" fill="#eef1f6"/>
<path d="M610 595 L930 595" stroke="#b9c0ce" stroke-width="4"/>
<rect x="540" y="760" width="18" height="80" fill="#2a2f38"/><rect x="1342" y="760" width="18" height="80" fill="#2a2f38"/>
<g>
<circle cx="735" cy="548" r="34" fill="#cfe0ff" opacity=".35" stroke="#1a1c22" stroke-width="7"/>
<circle cx="815" cy="548" r="34" fill="#cfe0ff" opacity=".35" stroke="#1a1c22" stroke-width="7"/>
<path d="M769 545 C775 535 785 535 781 545" stroke="#1a1c22" stroke-width="6" fill="none"/>
<path d="M701 540 L660 530 M849 540 L890 530" stroke="#1a1c22" stroke-width="5"/>
<path d="M720 532 L740 528 M800 532 L820 528" stroke="#fff" stroke-width="4" opacity=".9"/>
{glow(775, 548, 90, "#cfe0ff", 0.25)}
</g>
{fog(760, "#8aa6d6", 0.07)}
'''
save("s7", svg(s7, '<linearGradient id="wall7" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#141a24"/><stop offset="1" stop-color="#263040"/></linearGradient><clipPath id="win"><rect x="1150" y="160" width="360" height="380"/></clipPath>'))

# S8 — night again: figure in room nine doorway, glasses glinting
def watcher(cx, base, h, glint_op=1.0):
    s = h/420
    g = figure(cx, base, h, "#020202")
    ey = base - h*.9
    for dx in (-h*.032, h*.032):
        g += f'<circle cx="{cx+dx:.0f}" cy="{ey:.0f}" r="{h*.026:.0f}" fill="none" stroke="#ffd9d0" stroke-width="{max(2,h*.006):.1f}" opacity="{glint_op}"/>'
        g += f'<circle cx="{cx+dx:.0f}" cy="{ey:.0f}" r="{h*.06:.0f}" fill="#ff3b2f" opacity="{0.35*glint_op}" filter="url(#blur8)"/>'
        g += f'<circle cx="{cx+dx-h*.008:.0f}" cy="{ey-h*.008:.0f}" r="{h*.007:.0f}" fill="#fff"/>'
    return g

s8 = hallway(light="#ff4a3a", lightop=0.12, end_open=True, end_glow="#ff2a1f", ceiling_lights=False,
             extra=watcher(960, 660, 300) + fog(880, "#ff6a5a", 0.06))
save("s8", svg(s8, HALL_DEFS))

s8b = f'''
<rect width="{W}" height="{H}" fill="#050303"/>
<ellipse cx="960" cy="520" rx="700" ry="520" fill="#3a0a08" opacity=".7" filter="url(#blur60)"/>
<rect x="700" y="80" width="520" height="1000" fill="#020101"/>
<rect x="690" y="70" width="540" height="1010" fill="none" stroke="#2a1210" stroke-width="20"/>
{watcher(960, 1180, 1000)}
'''
save("s8b", svg(s8b))
