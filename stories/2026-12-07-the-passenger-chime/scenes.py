"""Scenes for 'The Passenger Chime'."""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *

NIGHT = sky("night", "#04050c", "#141632", "#2c2240")


def sedan(x, base, s=1.0, body="#0b0a12", hi="#2a2a3a", lights=True, tail=True):
    """Old sedan, side view, front facing left. x = left edge, base = ground line."""
    def P(px, py): return f"{x + px * s:.0f} {base - py * s:.0f}"
    out = [f'<path d="M{P(0,40)} L{P(0,95)} C{P(10,120)} {P(60,128)} {P(130,132)} L{P(200,140)} '
           f'C{P(250,210)} {P(300,225)} {P(360,226)} L{P(520,226)} C{P(570,222)} {P(610,180)} {P(650,140)} '
           f'L{P(760,128)} C{P(800,122)} {P(812,100)} {P(812,70)} L{P(812,40)} Z" fill="{body}"/>',
           # windows
           f'<path d="M{P(222,142)} C{P(262,200)} {P(300,212)} {P(360,212)} L{P(420,212)} L{P(420,142)} Z" fill="#1a1c2c"/>',
           f'<path d="M{P(436,142)} L{P(436,212)} L{P(518,212)} C{P(560,208)} {P(590,176)} {P(624,142)} Z" fill="#1a1c2c"/>',
           # chrome line
           f'<path d="M{P(20,100)} L{P(800,100)}" stroke="{hi}" stroke-width="{3*s:.0f}"/>',
           # wheels
           f'<circle cx="{x+150*s:.0f}" cy="{base-38*s:.0f}" r="{52*s:.0f}" fill="#050409"/>'
           f'<circle cx="{x+150*s:.0f}" cy="{base-38*s:.0f}" r="{22*s:.0f}" fill="#2b2b36"/>'
           f'<circle cx="{x+660*s:.0f}" cy="{base-38*s:.0f}" r="{52*s:.0f}" fill="#050409"/>'
           f'<circle cx="{x+660*s:.0f}" cy="{base-38*s:.0f}" r="{22*s:.0f}" fill="#2b2b36"/>']
    if lights:
        out.append(f'<ellipse cx="{x+8*s:.0f}" cy="{base-82*s:.0f}" rx="{10*s:.0f}" ry="{14*s:.0f}" fill="#fff1c4"/>')
    if tail:
        out.append(f'<rect x="{x+800*s:.0f}" y="{base-95*s:.0f}" width="{12*s:.0f}" height="{30*s:.0f}" fill="#d0202a"/>'
                   + glow(x + 812 * s, base - 80 * s, 30 * s, "#ff2a2a", 0.7))
    return "".join(out)


def belt_icon(cx, cy, s=1.0, color="#ff3030", op=1.0):
    return (f'<g opacity="{op}">{glow(cx, cy, 110 * s, color, 0.55)}'
            f'<g fill="{color}"><circle cx="{cx}" cy="{cy - 46 * s:.0f}" r="{17 * s:.0f}"/>'
            f'<path d="M{cx - 30*s:.0f} {cy + 55*s:.0f} L{cx - 30*s:.0f} {cy - 6*s:.0f} C{cx - 30*s:.0f} {cy - 22*s:.0f} {cx - 18*s:.0f} {cy - 26*s:.0f} {cx} {cy - 26*s:.0f} '
            f'C{cx + 18*s:.0f} {cy - 26*s:.0f} {cx + 30*s:.0f} {cy - 22*s:.0f} {cx + 30*s:.0f} {cy - 6*s:.0f} L{cx + 30*s:.0f} {cy + 55*s:.0f} Z"/></g>'
            f'<line x1="{cx - 34*s:.0f}" y1="{cy - 22*s:.0f}" x2="{cx + 30*s:.0f}" y2="{cy + 40*s:.0f}" stroke="#1a0506" stroke-width="{9*s:.0f}"/>'
            f'<line x1="{cx - 34*s:.0f}" y1="{cy - 22*s:.0f}" x2="{cx + 30*s:.0f}" y2="{cy + 40*s:.0f}" stroke="{color}" stroke-width="{4*s:.0f}" opacity="0.5"/></g>')


def trees(y, n, color, hmin=200, hmax=420, x0=0, x1=W):
    out = []
    for _ in range(n):
        x = rnd.randint(x0, x1); h = rnd.randint(hmin, hmax); w = h * 0.28
        out.append(f'<polygon points="{x},{y - h} {x - w:.0f},{y} {x + w:.0f},{y}" fill="{color}"/>')
    return "".join(out)


# ---------- interior pieces (driver POV) ----------
def windshield(road=True, extra=""):
    return f'''
<rect width="{W}" height="{H}" fill="#05060b"/>
<path d="M330 120 L1610 120 L1720 640 L220 640 Z" fill="url(#ws)"/>
<g clip-path="url(#wsclip)">
{trees(470, 60, "#070810", 120, 300)}
{'<path d="M940 470 L980 470 L1400 640 L520 640 Z" fill="#1f2028"/><path d="M958 470 L962 470 L975 640 L945 640Z" fill="#c9b55a" opacity="0.35"/>' if road else ''}
<ellipse cx="960" cy="600" rx="420" ry="90" fill="#e8dcaa" opacity="0.12" filter="url(#blur30)"/>
{fog(500, "#8f97b4", 0.12, 60)}
{extra}
</g>
<path d="M330 120 L1610 120 L1720 640 L220 640 Z" fill="none" stroke="#0d0e15" stroke-width="40"/>
<rect x="880" y="130" width="160" height="46" rx="10" fill="#0b0b12"/>
'''

WS_DEFS = NIGHT + '''<linearGradient id="ws" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05060f"/>
<stop offset="0.7" stop-color="#151835"/><stop offset="1" stop-color="#241d36"/></linearGradient>
<clipPath id="wsclip"><path d="M330 120 L1610 120 L1720 640 L220 640 Z"/></clipPath>
<linearGradient id="seat" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1c1a22"/><stop offset="1" stop-color="#0d0c12"/></linearGradient>'''


def dash(belt_op=0.6, belt_s=0.45):
    return f'''
<path d="M0 640 L1920 640 L1920 790 C1500 760 420 760 0 790 Z" fill="#100f16"/>
<path d="M0 640 L1920 640 L1920 660 L0 660 Z" fill="#1d1c26"/>
<rect x="430" y="665" width="360" height="90" rx="40" fill="#08080d"/>
<circle cx="530" cy="710" r="34" fill="#0f1a1d" stroke="#3a6670" stroke-width="3"/><line x1="530" y1="710" x2="552" y2="690" stroke="#e08a3a" stroke-width="4"/>
<circle cx="690" cy="710" r="34" fill="#0f1a1d" stroke="#3a6670" stroke-width="3"/><line x1="690" y1="710" x2="668" y2="694" stroke="#e08a3a" stroke-width="4"/>
{belt_icon(610, 712, belt_s, op=belt_op)}
<rect x="880" y="680" width="170" height="50" rx="6" fill="#0a1418"/>
<rect x="890" y="690" width="150" height="30" rx="4" fill="#3fbfa0" opacity="0.25"/>
'''


def wheel():
    return '''
<circle cx="610" cy="960" r="250" fill="none" stroke="#07070b" stroke-width="54"/>
<circle cx="610" cy="960" r="250" fill="none" stroke="#25232e" stroke-width="4" opacity="0.6"/>
<path d="M380 980 C480 900 740 900 840 980" stroke="#07070b" stroke-width="60" fill="none"/>
<circle cx="610" cy="960" r="70" fill="#0a090f"/>'''


def pass_seat(belted=True, extra=""):
    belt = ('<path d="M1395 470 C1300 600 1180 760 1060 920" stroke="#2b2a33" stroke-width="34" fill="none"/>'
            '<path d="M1395 470 C1300 600 1180 760 1060 920" stroke="#45434f" stroke-width="3" fill="none"/>'
            '<path d="M1360 930 L1060 920" stroke="#2b2a33" stroke-width="30"/>'
            '<rect x="1030" y="900" width="60" height="44" rx="8" fill="#8f8e98"/><rect x="1030" y="900" width="60" height="44" rx="8" fill="#ff4040" opacity="0.15"/>') if belted else \
           ('<path d="M1395 470 C1410 620 1420 760 1425 900" stroke="#2b2a33" stroke-width="34" fill="none"/>'
            '<rect x="1400" y="890" width="50" height="40" rx="8" fill="#6d6c76"/>')
    return f'''
<path d="M1040 1080 L1050 560 C1055 470 1110 430 1210 430 C1310 430 1370 470 1375 560 L1400 1080 Z" fill="url(#seat)"/>
<path d="M1120 430 C1120 330 1150 300 1210 300 C1270 300 1300 330 1300 430 Z" fill="#17161d"/>
<rect x="1170" y="425" width="12" height="30" fill="#2c2b33"/><rect x="1240" y="425" width="12" height="30" fill="#2c2b33"/>
<path d="M1060 600 L1380 600" stroke="#0a090e" stroke-width="4"/><path d="M1055 760 L1390 760" stroke="#0a090e" stroke-width="4"/>
<rect x="1380" y="250" width="60" height="830" fill="#0a0a10"/>
{extra}
{belt}
<rect x="900" y="820" width="120" height="260" fill="#09080d"/>'''


# S1 — old man hands over the keys in his driveway
scenes = {}
oldman = '''<g fill="#030306">
<path d="M1262 860 L1270 700 C1250 660 1240 610 1262 580 C1285 555 1320 560 1335 590 C1350 625 1345 680 1330 700 L1338 860 Z"/>
<ellipse cx="1262" cy="560" rx="30" ry="34"/>
<path d="M1222 540 L1300 540 L1292 528 C1280 515 1240 515 1230 528 Z"/>
<path d="M1265 620 C1240 640 1215 655 1185 660" stroke="#030306" stroke-width="20" stroke-linecap="round" fill="none"/>
<path d="M1335 640 C1345 700 1360 760 1372 860" stroke="#030306" stroke-width="10" fill="none"/>
</g>'''
save("s1", svg(f'''
<rect width="{W}" height="{H}" fill="url(#night)"/>{stars(140, 520)}{moon(560, 230, 80)}
<path d="M0 720 C500 690 1300 700 1920 690 L1920 1080 L0 1080Z" fill="#12101c"/>
<g fill="#07060c"><polygon points="1080,720 1080,450 1300,330 1520,450 1520,720"/><rect x="1400" y="340" width="36" height="80"/></g>
{lit_window(1340, 520, 80, 90, "#e09a45")}
<rect x="1150" y="600" width="70" height="120" fill="#0d0b12"/>
{glow(1250, 560, 70, "#ffcf7a", 0.8)}<circle cx="1250" cy="560" r="9" fill="#ffe7b0"/>
{trees(730, 12, "#06050a", 180, 340, 0, 500)}
<path d="M0 860 L1920 840 L1920 1080 L0 1080Z" fill="#1a1824"/>
{sedan(500, 870, 0.95)}
<ellipse cx="900" cy="872" rx="440" ry="18" fill="#000" opacity="0.6"/>
{oldman}
<path d="M1178 652 l14 6 l-4 12 l-14 -6 Z" fill="#e8d27a"/>{glow(1182, 660, 22, "#ffe08a", 0.9)}
{fog(880, "#9aa2c0", 0.12, 80)}{grass(1080, 200, "#0b0a12", (14, 40))}
''', NIGHT))

# S2 — the seatbelt light on the dash
save("s2", svg(f'''
<rect width="{W}" height="{H}" fill="#06060a"/>
<ellipse cx="960" cy="540" rx="560" ry="260" fill="#151420"/>
<rect x="470" y="340" width="980" height="400" rx="190" fill="#0a0a10" stroke="#1d1c26" stroke-width="14"/>
<circle cx="700" cy="540" r="150" fill="#0c1619" stroke="#2f5a63" stroke-width="5"/>
<circle cx="1220" cy="540" r="150" fill="#0c1619" stroke="#2f5a63" stroke-width="5"/>
{''.join(f'<line x1="{700 + 125*__import__("math").cos(a/10*3.14159*1.5+2.4):.0f}" y1="{540 + 125*__import__("math").sin(a/10*3.14159*1.5+2.4):.0f}" x2="{700 + 140*__import__("math").cos(a/10*3.14159*1.5+2.4):.0f}" y2="{540 + 140*__import__("math").sin(a/10*3.14159*1.5+2.4):.0f}" stroke="#5fa7b2" stroke-width="5"/>' for a in range(11))}
{''.join(f'<line x1="{1220 + 125*__import__("math").cos(a/10*3.14159*1.5+2.4):.0f}" y1="{540 + 125*__import__("math").sin(a/10*3.14159*1.5+2.4):.0f}" x2="{1220 + 140*__import__("math").cos(a/10*3.14159*1.5+2.4):.0f}" y2="{540 + 140*__import__("math").sin(a/10*3.14159*1.5+2.4):.0f}" stroke="#5fa7b2" stroke-width="5"/>' for a in range(11))}
<line x1="700" y1="540" x2="640" y2="460" stroke="#ff8a3a" stroke-width="7" stroke-linecap="round"/><circle cx="700" cy="540" r="14" fill="#222"/>
<line x1="1220" y1="540" x2="1180" y2="440" stroke="#ff8a3a" stroke-width="7" stroke-linecap="round"/><circle cx="1220" cy="540" r="14" fill="#222"/>
{belt_icon(960, 540, 1.25)}
<path d="M200 1080 C300 850 700 790 960 790 C1220 790 1620 850 1720 1080" stroke="#050408" stroke-width="80" fill="none"/>
''', ""))

# S3 — car on the back road at midnight
save("s3", svg(f'''
<rect width="{W}" height="{H}" fill="url(#night)"/>{stars(120, 420)}{moon(1300, 180, 60)}
{trees(700, 40, "#0b0b18", 260, 480)}
{fog(690, "#8890b0", 0.16, 90)}
{trees(760, 30, "#06060d", 300, 560)}
<path d="M0 760 L1920 740 L1920 1080 L0 1080 Z" fill="#0d0c14"/>
<path d="M0 820 L1920 800 L1920 900 L0 930 Z" fill="#1b1b24"/>
<path d="M555 870 L80 760 L80 1000 Z" fill="#f4e7b4" opacity="0.18" filter="url(#blur30)"/>
{sedan(555, 905, 0.85)}
<ellipse cx="900" cy="906" rx="380" ry="14" fill="#000" opacity="0.6"/>
{fog(880, "#aab3c8", 0.1, 90)}{grass(1080, 180, "#07060c", (20, 50))}
''', NIGHT))

# S4 — the empty passenger seat, belt buckled
save("s4", svg(windshield() + dash() + pass_seat(True) + wheel() +
               glow(1220, 820, 260, "#ff3030", 0.07), WS_DEFS))

# S5 — parked in the driveway, saying goodnight
save("s5", svg(f'''
<rect width="{W}" height="{H}" fill="url(#night)"/>{stars(120, 450)}
<g fill="#07060c"><polygon points="520,760 520,470 800,330 1080,470 1080,760"/><rect x="1080" y="560" width="420" height="200"/></g>
<rect x="1140" y="610" width="300" height="150" fill="#0d0c14"/>
<line x1="1460" y1="300" x2="1460" y2="760" stroke="#06050a" stroke-width="12"/>
<path d="M1460 300 L1400 300" stroke="#06050a" stroke-width="10"/>{glow(1395, 310, 120, "#ffcf80", 0.45)}<circle cx="1395" cy="312" r="14" fill="#ffe2a8"/>
<path d="M1395 320 L1180 900 L1610 900 Z" fill="#ffd38a" opacity="0.07"/>
<path d="M0 760 L1920 760 L1920 1080 L0 1080 Z" fill="#14121c"/>
{sedan(620, 930, 0.95, lights=False)}
<ellipse cx="1000" cy="932" rx="420" ry="16" fill="#000" opacity="0.6"/>
{glow(940, 760, 46, "#ff3030", 0.55)}
{fog(900, "#9aa2c0", 0.1, 70)}{grass(1080, 200, "#09080f", (14, 38))}
''', NIGHT))

# S6 — radio loud, the chime light pulsing
save("s6", svg(f'''
<rect width="{W}" height="{H}" fill="#06050a"/>
<path d="M0 260 L1920 260 L1920 1080 L0 1080 Z" fill="#100f16"/>
<rect x="0" y="0" width="{W}" height="260" fill="#090a14"/>
<path d="M0 260 C600 300 1320 300 1920 260" stroke="#1e1d28" stroke-width="10" fill="none"/>
<rect x="640" y="560" width="640" height="300" rx="20" fill="#08080c" stroke="#1f1e28" stroke-width="6"/>
<rect x="690" y="600" width="540" height="110" rx="8" fill="#062018"/>
{''.join(f'<rect x="{710 + i*42}" y="{700 - h}" width="28" height="{h}" fill="#3fe0b0" opacity="0.85"/>' for i, h in enumerate([30,60,85,50,75,90,40,65,80,35,55,25]))}
{glow(960, 660, 200, "#3fe0b0", 0.18)}
<circle cx="740" cy="790" r="38" fill="#141319" stroke="#2c2b36" stroke-width="5"/><circle cx="1180" cy="790" r="38" fill="#141319" stroke="#2c2b36" stroke-width="5"/>
{''.join(f'<rect x="{830 + i*70}" y="770" width="50" height="40" rx="6" fill="#1a1922"/>' for i in range(4))}
{belt_icon(960, 420, 1.15)}
{glow(960, 420, 330, "#ff2020", 0.22)}
<path d="M-60 1080 C40 880 300 820 470 840" stroke="#050408" stroke-width="70" fill="none"/>
''', ""))

# S7 — something leans in from the passenger seat
leaner = '''<g fill="#020203">
<path d="M1030 1080 C1040 900 1050 760 1090 680 C1120 620 1180 590 1260 595 C1330 600 1370 650 1375 720 L1390 1080 Z"/>
<path d="M1120 650 C1080 600 1040 560 990 535" stroke="#020203" stroke-width="80" fill="none" stroke-linecap="round"/>
<ellipse cx="940" cy="505" rx="70" ry="86" transform="rotate(-40 940 505)"/>
<path d="M1110 700 C1040 760 960 800 880 830" stroke="#020203" stroke-width="44" fill="none" stroke-linecap="round"/>
<path d="M880 830 l-30 10 m30 -10 l-26 22 m26 -22 l-14 28" stroke="#020203" stroke-width="10" stroke-linecap="round"/>
</g>
<ellipse cx="920" cy="520" rx="120" ry="140" fill="#ff2020" opacity="0.08" filter="url(#blur30)"/>'''
save("s7", svg(windshield() + dash(1.0, 0.55) + pass_seat(False, leaner) +
               '<path d="M1395 470 C1410 620 1420 760 1425 900" stroke="#2b2a33" stroke-width="34" fill="none"/>' +
               glow(1000, 500, 220, "#ff2020", 0.12) + wheel(), WS_DEFS))


# S8 — the back seat
def back_seat(buckled):
    belt = ('<path d="M1100 380 C1050 520 990 640 930 760" stroke="#34323d" stroke-width="30" fill="none"/>'
            '<path d="M930 760 L1130 770" stroke="#34323d" stroke-width="26"/>'
            '<rect x="895" y="738" width="56" height="44" rx="8" fill="#9a99a3"/>'
            + glow(930, 600, 200, "#ff2020", 0.16)) if buckled else \
           ('<path d="M1100 380 C1110 520 1112 640 1110 760" stroke="#34323d" stroke-width="30" fill="none"/>'
            '<rect x="1090" y="750" width="44" height="40" rx="8" fill="#7c7b85"/><rect x="900" y="760" width="40" height="36" rx="6" fill="#2a2930"/>')
    return f'''
<rect width="{W}" height="{H}" fill="#06050a"/>
<path d="M300 0 L1620 0 L1620 380 L300 380 Z" fill="#0b0a12"/>
<path d="M520 90 L1400 90 L1460 330 L460 330 Z" fill="#100a10"/>
<path d="M520 90 L1400 90 L1460 330 L460 330 Z" fill="#ff2020" opacity="0.10"/>
{glow(560, 300, 80, "#ff2020", 0.5)}{glow(1360, 300, 80, "#ff2020", 0.5)}
<path d="M560 180 L1360 180 L1380 300 L540 300 Z" fill="#1a0b10" opacity="0.6"/>
<path d="M440 380 L1480 380 L1520 700 L400 700 Z" fill="url(#seat)"/>
<rect x="520" y="300" width="150" height="90" rx="30" fill="#18171e"/><rect x="890" y="300" width="150" height="90" rx="30" fill="#18171e"/><rect x="1250" y="300" width="150" height="90" rx="30" fill="#18171e"/>
<path d="M793 380 L780 700 M1127 380 L1140 700" stroke="#08070c" stroke-width="5"/>
<path d="M380 700 L1540 700 L1600 900 L320 900 Z" fill="#141319"/>
<path d="M320 900 L1600 900 L1600 1080 L320 1080 Z" fill="#08070c"/>
{belt}
<path d="M0 0 L380 0 L380 1080 L0 1080 Z" fill="#030306"/>
<path d="M1540 0 L1920 0 L1920 1080 L1540 1080 Z" fill="#030306"/>
<path d="M1540 200 C1620 200 1660 260 1660 380 L1660 1080 L1540 1080 Z" fill="#121118"/>
<path d="M1560 300 C1590 420 1600 600 1590 800" stroke="#34323d" stroke-width="26" fill="none"/>
'''

save("s8", svg(back_seat(False), WS_DEFS))
save("s8b", svg(back_seat(True), WS_DEFS))
