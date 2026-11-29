"""Room Eight — scenes. Run inside this folder: python3 scenes.py"""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *
import random
r = random.Random(11)

def person(cx, base, h, color="#050407"):
    """Ordinary human silhouette (rounder head, shoulders)."""
    s = h / 100
    return (f'<g fill="{color}"><circle cx="{cx}" cy="{base - 90*s:.0f}" r="{8*s:.0f}"/>'
            f'<path d="M{cx-14*s:.0f} {base} L{cx-12*s:.0f} {base-50*s:.0f} C{cx-16*s:.0f} {base-72*s:.0f} {cx-12*s:.0f} {base-80*s:.0f} {cx:.0f} {base-81*s:.0f} '
            f'C{cx+12*s:.0f} {base-80*s:.0f} {cx+16*s:.0f} {base-72*s:.0f} {cx+12*s:.0f} {base-50*s:.0f} L{cx+14*s:.0f} {base} Z"/></g>')

def girl(cx, base, h, color="#07060a", arm=None):
    """Small girl silhouette with pigtails and a dress. arm: (dx, dy) end of a raised arm."""
    s = h / 100
    out = (f'<g fill="{color}"><circle cx="{cx}" cy="{base-82*s:.0f}" r="{12*s:.0f}"/>'
           f'<circle cx="{cx-14*s:.0f}" cy="{base-86*s:.0f}" r="{6*s:.0f}"/><circle cx="{cx+14*s:.0f}" cy="{base-86*s:.0f}" r="{6*s:.0f}"/>'
           f'<path d="M{cx-8*s:.0f} {base-70*s:.0f} L{cx+8*s:.0f} {base-70*s:.0f} L{cx+22*s:.0f} {base-30*s:.0f} L{cx-22*s:.0f} {base-30*s:.0f} Z"/>'
           f'<rect x="{cx-10*s:.0f}" y="{base-32*s:.0f}" width="{6*s:.0f}" height="{32*s:.0f}"/><rect x="{cx+4*s:.0f}" y="{base-32*s:.0f}" width="{6*s:.0f}" height="{32*s:.0f}"/></g>')
    if arm:
        out += (f'<path d="M{cx+6*s:.0f} {base-64*s:.0f} L{cx+arm[0]*s:.0f} {base-arm[1]*s:.0f}" stroke="{color}" '
                f'stroke-width="{5*s:.0f}" stroke-linecap="round"/>')
    return out

def monster(cx, base, h, color="#06050a", kneel=False):
    """Me, in a shaggy costume with a horned rubber mask."""
    s = h / 100
    b = base if not kneel else base
    body_top = b - 78*s if not kneel else b - 58*s
    head_y = body_top - 10*s
    fringe = "".join(f'L{cx-26*s + i*52*s/10:.0f} {b - (0 if i % 2 else 6*s):.0f} ' for i in range(11))
    return (f'<g fill="{color}">'
            f'<path d="M{cx-18*s:.0f} {body_top:.0f} C{cx-30*s:.0f} {body_top+20*s:.0f} {cx-30*s:.0f} {b-20*s:.0f} {cx-26*s:.0f} {b:.0f} {fringe} '
            f'C{cx+30*s:.0f} {b-20*s:.0f} {cx+30*s:.0f} {body_top+20*s:.0f} {cx+18*s:.0f} {body_top:.0f} Z"/>'
            f'<ellipse cx="{cx}" cy="{head_y:.0f}" rx="{13*s:.0f}" ry="{15*s:.0f}"/>'
            f'<path d="M{cx-9*s:.0f} {head_y-10*s:.0f} C{cx-22*s:.0f} {head_y-22*s:.0f} {cx-20*s:.0f} {head_y-32*s:.0f} {cx-14*s:.0f} {head_y-38*s:.0f} C{cx-12*s:.0f} {head_y-28*s:.0f} {cx-6*s:.0f} {head_y-20*s:.0f} {cx-3*s:.0f} {head_y-14*s:.0f} Z"/>'
            f'<path d="M{cx+9*s:.0f} {head_y-10*s:.0f} C{cx+22*s:.0f} {head_y-22*s:.0f} {cx+20*s:.0f} {head_y-32*s:.0f} {cx+14*s:.0f} {head_y-38*s:.0f} C{cx+12*s:.0f} {head_y-28*s:.0f} {cx+6*s:.0f} {head_y-20*s:.0f} {cx+3*s:.0f} {head_y-14*s:.0f} Z"/>'
            f'</g>')

def door(x, y, w, h, num, open_=False, light="#ff3b2f", frame="#1a1214", fill="#120b0d"):
    out = f'<rect x="{x-8}" y="{y-8}" width="{w+16}" height="{h+8}" fill="{frame}"/>'
    if open_:
        out += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#000"/>'
    else:
        out += (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>'
                f'<rect x="{x+w*0.15:.0f}" y="{y+h*0.1:.0f}" width="{w*0.7:.0f}" height="{h*0.32:.0f}" fill="none" stroke="#000" stroke-width="3" opacity="0.6"/>'
                f'<rect x="{x+w*0.15:.0f}" y="{y+h*0.5:.0f}" width="{w*0.7:.0f}" height="{h*0.38:.0f}" fill="none" stroke="#000" stroke-width="3" opacity="0.6"/>'
                f'<circle cx="{x+w*0.82:.0f}" cy="{y+h*0.52:.0f}" r="{max(3, w*0.04):.0f}" fill="#8a6a3a"/>')
    if num:
        fs = max(14, int(w * 0.28))
        out += (f'<rect x="{x+w/2-fs*0.7:.0f}" y="{y-fs*1.9:.0f}" width="{fs*1.4:.0f}" height="{fs*1.3:.0f}" fill="#2a1a12" stroke="#5a3a22" stroke-width="2"/>'
                f'<text x="{x+w/2:.0f}" y="{y-fs*0.85:.0f}" text-anchor="middle" font-family="{SERIF}" font-size="{fs}" fill="#d9c9a0">{num}</text>')
    return out

# ---------- s1: the haunted house attraction at night ----------
line = "".join(person(x, 905 + r.randint(-4, 4), r.randint(78, 98), "#06050a") for x in range(560, 900, 34))
trees = dead_tree(250, 820, 380, "#07070c") + dead_tree(1650, 830, 420, "#07070c", 1.1)
pumpkins = "".join(f'<ellipse cx="{x}" cy="{y}" rx="22" ry="17" fill="#d0661c"/><ellipse cx="{x}" cy="{y}" rx="34" ry="26" fill="#ff8a2a" opacity="0.35" filter="url(#blur8)"/>'
                   f'<path d="M{x-8} {y-2} l4 -6 l4 6z M{x+4} {y-2} l4 -6 l4 6z M{x-10} {y+6} q10 6 20 0" fill="#3a1606"/>' for x, y in ((1140, 905), (1230, 912), (700, 975)))
s1 = f'''
<rect width="{W}" height="{H}" fill="url(#sky1)"/>{stars(150, 520)}{moon(1380, 200, 80)}
<path d="M0 820 C400 790 900 800 1300 810 C1600 818 1800 805 1920 812 L1920 1080 L0 1080Z" fill="#110d1c"/>
{trees}
<g fill="#08070d">
<polygon points="700,860 700,520 960,330 1220,520 1220,860"/>
<rect x="1040" y="300" width="44" height="120"/>
<polygon points="1220,860 1220,600 1380,600 1380,860"/><polygon points="1205,610 1300,540 1395,610"/>
<polygon points="620,870 620,700 1300,700 1300,870"/><polygon points="600,712 960,640 1320,712"/>
</g>
{lit_window(800, 560, 64, 84, "#c8261c")}{lit_window(1060, 560, 64, 84, "#c8261c")}{lit_window(1270, 640, 50, 70, "#ff9a3a")}
<rect x="900" y="740" width="120" height="130" fill="#2a0806"/><rect x="900" y="740" width="120" height="130" fill="#ff3b2f" opacity="0.5" filter="url(#blur30)"/>
<rect x="760" y="690" width="400" height="56" fill="#140a08" stroke="#5a2a14" stroke-width="3"/>
<text x="960" y="732" text-anchor="middle" font-family="{SERIF}" font-size="40" fill="#ff7a3a" letter-spacing="8">HAUNTED HOUSE</text>
<rect x="760" y="690" width="400" height="56" fill="#ff6a2a" opacity="0.12" filter="url(#blur30)"/>
<polygon points="960,250 700,1080 1220,1080" fill="#cfe0ff" opacity="0.05"/>
{line}{pumpkins}
<path d="M0 930 C500 905 1300 918 1920 905 L1920 1080 L0 1080Z" fill="#0b0914"/>{grass(1080, 260, "#05040a", (18, 46))}
{fog(900, "#b8a8c8", 0.22, 90)}{fog(1000, "#9a90b0", 0.15, 120)}
'''
save("s1", svg(s1, sky("sky1", "#04040c", "#1c1236", "#4a1e36")))

# ---------- s2: the hallway of seven doors, manager with clipboard ----------
doorsL = "".join(door(x, y, w, h, n) for (x, y, w, h, n) in ((620, 470, 70, 190, "1"), (700, 450, 86, 230, "3")) )
s2 = f'''
<rect width="{W}" height="{H}" fill="#0c0708"/>
<polygon points="440,120 860,380 860,700 440,1000" fill="url(#wl)"/>
<polygon points="1480,120 1060,380 1060,700 1480,1000" fill="url(#wr)"/>
<polygon points="440,120 1480,120 1060,380 860,380" fill="#070405"/>
<polygon points="440,1000 860,700 1060,700 1480,1000 1480,1080 440,1080" fill="#1c100c"/>
<rect x="860" y="380" width="200" height="320" fill="#050304"/>
{door(905, 470, 110, 230, "7", open_=True)}
{glow(960, 600, 70, "#ff2a1a", 0.35)}
{door(560, 400, 90, 420, "")}
<text x="520" y="380" text-anchor="middle" font-family="{SERIF}" font-size="30" fill="#d9c9a0">1</text>
{door(720, 450, 70, 300, "")}<text x="740" y="440" font-family="{SERIF}" font-size="24" fill="#b9a980">3</text>
{door(1280, 400, 90, 420, "")}<text x="1400" y="380" text-anchor="middle" font-family="{SERIF}" font-size="30" fill="#d9c9a0">2</text>
{door(1130, 450, 70, 300, "")}<text x="1170" y="440" font-family="{SERIF}" font-size="24" fill="#b9a980">4</text>
<g stroke="#3a2020" stroke-width="2" opacity="0.6"><path d="M470 220 l40 300 M500 160 l-20 200 M1440 200 l-30 260"/></g>
<g fill="#2a1416"><path d="M600 170 q40 60 10 120 q30 -40 -10 -120z M1330 180 q-30 70 0 130 q-20 -60 0 -130z"/></g>
<circle cx="960" cy="200" r="14" fill="#ffd9a0"/>{glow(960, 210, 120, "#ffb060", 0.25)}
<line x1="960" y1="120" x2="960" y2="190" stroke="#222" stroke-width="3"/>
<polygon points="940,210 980,210 1160,1080 760,1080" fill="#ffcf8a" opacity="0.05"/>
{person(960, 1010, 380, "#030203")}
<rect x="990" y="760" width="60" height="80" fill="#c8bca0" transform="rotate(-12 1020 800)"/>
<g stroke="#4a4030" stroke-width="3" transform="rotate(-12 1020 800)"><line x1="998" y1="780" x2="1040" y2="780"/><line x1="998" y1="795" x2="1040" y2="795"/><line x1="998" y1="810" x2="1030" y2="810"/></g>
{fog(980, "#c0a0a0", 0.12, 80)}
'''
save("s2", svg(s2, '<linearGradient id="wl" x1="0" x2="1"><stop offset="0" stop-color="#2a1516"/><stop offset="1" stop-color="#140a0b"/></linearGradient>'
                   '<linearGradient id="wr" x1="1" x2="0"><stop offset="0" stop-color="#2a1516"/><stop offset="1" stop-color="#140a0b"/></linearGradient>'))

# ---------- s3: the exit on Halloween night; a little girl stops me ----------
s3 = f'''
<rect width="{W}" height="{H}" fill="url(#sky3)"/>{stars(100, 400, 0.5)}
<rect x="560" y="180" width="800" height="760" fill="#0a0709"/>
<rect x="760" y="330" width="260" height="560" fill="#1b0c0c"/>
<rect x="770" y="340" width="240" height="550" fill="#3a0d0c"/>
{glow(890, 600, 200, "#ff3b2f", 0.35)}
<rect x="800" y="260" width="180" height="56" fill="#0b2a12" stroke="#1a4a22" stroke-width="3"/>
<text x="890" y="302" text-anchor="middle" font-family="{SANS}" font-weight="bold" font-size="38" fill="#7dff8a" letter-spacing="4">EXIT</text>
{glow(890, 288, 90, "#5aff6a", 0.25)}
<path d="M0 900 L1920 900 L1920 1080 L0 1080Z" fill="#0d0a10"/>
<g fill="#ffcf7a">{''.join(f'<circle cx="{x}" cy="{196 + 14*((x//60)%2)}" r="5"/>' for x in range(580, 1360, 60))}</g>
<path d="M560 196 {' '.join(f'Q{x+30} 222 {x+60} 196' for x in range(560, 1360, 60))}" stroke="#222" stroke-width="2" fill="none"/>
{glow(960, 200, 300, "#ffb050", 0.12)}
{monster(1130, 930, 330)}
{eyes(1130, 650, 22, 5, "#ffcf8a")}
{girl(900, 930, 200, "#07060a", arm=(52, 62))}
{fog(930, "#c0b0c8", 0.2, 70)}{grass(1080, 200, "#06050a", (16, 40))}
'''
save("s3", svg(s3, sky("sky3", "#050510", "#160e26", "#2a1428")))

# ---------- s4: close: she tugs my sleeve; through the door behind her, a dark doorway ----------
s4 = f'''
<rect width="{W}" height="{H}" fill="#0b0608"/>
<rect x="520" y="140" width="880" height="760" fill="#140a0b"/>
<g stroke="#241214" stroke-width="3">{''.join(f'<line x1="{x}" y1="140" x2="{x}" y2="900"/>' for x in range(560, 1400, 60))}</g>
<rect x="620" y="260" width="240" height="640" fill="#000"/>
<rect x="612" y="252" width="256" height="648" fill="none" stroke="#2a1a14" stroke-width="10"/>
{glow(740, 560, 140, "#3a0a0a", 0.5)}
{figure(740, 900, 520, "#1a0a0b")}
<path d="M0 900 L1920 900 L1920 1080 L0 1080Z" fill="#100a0c"/>
<polygon points="620,900 860,900 1000,1080 480,1080" fill="#000" opacity="0.5"/>
{monster(1180, 1080, 640, "#050407", kneel=True)}
{girl(950, 1060, 330, "#020103", arm=(58, 78))}
{glow(740, 300, 160, "#ff3b2f", 0.12)}
{fog(1000, "#a090a0", 0.14, 90)}
'''
save("s4", svg(s4))

# ---------- s5: "Eight." She points back inside; at the end of the hall, a door marked 8, someone standing still ----------
s5 = f'''
<rect width="{W}" height="{H}" fill="#060304"/>
<polygon points="460,80 870,400 870,690 460,1040" fill="url(#wl5)"/>
<polygon points="1460,80 1050,400 1050,690 1460,1040" fill="url(#wr5)"/>
<polygon points="460,1040 870,690 1050,690 1460,1040 1460,1080 460,1080" fill="#120909"/>
<rect x="870" y="400" width="180" height="290" fill="#020101"/>
{door(905, 470, 110, 220, "8", open_=True)}
{glow(960, 580, 90, "#ff2a1a", 0.45)}
{figure(960, 690, 205, "#000")}
{eyes(960, 516, 14, 3, "#ff3b2f")}
{door(560, 380, 90, 460, "")}{door(1270, 380, 90, 460, "")}
{door(740, 460, 60, 280, "")}{door(1120, 460, 60, 280, "")}
<polygon points="960,560 760,1080 1160,1080" fill="#ff3b2f" opacity="0.05"/>
{girl(700, 1070, 300, "#010001", arm=(62, 88))}
{fog(760, "#a06060", 0.10, 60)}
'''
save("s5", svg(s5, '<linearGradient id="wl5" x1="0" x2="1"><stop offset="0" stop-color="#1e0e0f"/><stop offset="1" stop-color="#0c0506"/></linearGradient>'
                   '<linearGradient id="wr5" x1="1" x2="0"><stop offset="0" stop-color="#1e0e0f"/><stop offset="1" stop-color="#0c0506"/></linearGradient>'))

# ---------- s6: alarm — lights up, flashlights sweep the room ----------
props = (f'<g fill="#3a3a40"><rect x="620" y="760" width="200" height="120"/><rect x="640" y="700" width="20" height="60"/>'
         f'<rect x="1150" y="560" width="120" height="320"/><path d="M1150 560 l60 -40 l60 40z"/></g>'
         f'<g fill="#5a5a60"><ellipse cx="1000" cy="860" rx="80" ry="22"/></g>'
         f'<g fill="#2a2a30"><rect x="700" y="420" width="50" height="70" rx="20"/><rect x="760" y="430" width="50" height="60" rx="20"/></g>')
beams = "".join(f'<polygon points="{x},1000 {x2-60},{y2} {x2+60},{y2+40}" fill="#fff6d8" opacity="0.10"/>'
                f'<ellipse cx="{x2}" cy="{y2+20}" rx="70" ry="50" fill="#fff6d8" opacity="0.25" filter="url(#blur8)"/>' for x, x2, y2 in ((700, 900, 380), (1200, 1120, 300), (980, 760, 520)))
alarm = f'<circle cx="960" cy="150" r="30" fill="#ff2a1a"/>{glow(960, 150, 160, "#ff2a1a", 0.5)}'
s6 = f'''
<rect width="{W}" height="{H}" fill="#2a2a30"/>
<rect x="440" y="120" width="1040" height="760" fill="#3c3c44"/>
<g stroke="#4a4a52" stroke-width="2">{''.join(f'<line x1="{x}" y1="120" x2="{x}" y2="880"/>' for x in range(480, 1480, 80))}</g>
<rect x="440" y="880" width="1040" height="200" fill="#1e1e24"/>
{props}
<g fill="#e8e8f0">{''.join(f'<rect x="{x}" y="130" width="120" height="16"/>' for x in (560, 1240))}</g>
{glow(620, 150, 160, "#ffffff", 0.25)}{glow(1300, 150, 160, "#ffffff", 0.25)}
{alarm}
<rect x="440" y="120" width="1040" height="960" fill="#ff1a0a" opacity="0.07"/>
{beams}
{person(700, 1060, 300, "#08080c")}{person(1220, 1050, 290, "#08080c")}
{fog(1000, "#cccccc", 0.08, 60)}
'''
save("s6", svg(s6))

# ---------- s7: flashlight on a blank wall — no eighth door ----------
bricks = "".join(f'<rect x="{x + (40 if (y//40)%2 else 0)}" y="{y}" width="76" height="36" fill="#2a1e1c" opacity="{r.uniform(0.7, 1):.2f}"/>'
                 for y in range(80, 1000, 40) for x in range(360, 1600, 80))
s7 = f'''
<rect width="{W}" height="{H}" fill="#060404"/>
{bricks}
<rect width="{W}" height="{H}" fill="#000" opacity="0.6"/>
<circle cx="960" cy="520" r="290" fill="#fff0c8" opacity="0.18"/>
<circle cx="960" cy="520" r="230" fill="#fff0c8" opacity="0.14"/>
{glow(960, 520, 200, "#fff0c8", 0.25)}
<rect x="870" y="380" width="180" height="420" fill="none" stroke="#120a08" stroke-width="5" opacity="0.55" stroke-dasharray="6 14"/>
<g fill="#120a08" opacity="0.6"><rect x="940" y="320" width="40" height="40"/></g>
<path d="M960 1080 L860 560 L1060 560Z" fill="#fff0c8" opacity="0.05"/>
<path d="M0 950 L1920 950 L1920 1080 L0 1080Z" fill="#0a0606"/>
{fog(950, "#b0a090", 0.12, 70)}
'''
save("s7", svg(s7))

# ---------- s8: the cast list on the board ----------
def castlist(red_last):
    rows = ""
    for i in range(8):
        y = 330 + i * 64
        col = "#9a1a14" if (i == 7 and red_last) else "#3a3226"
        rows += (f'<text x="760" y="{y}" font-family="{MONO}" font-size="30" fill="{col}">ROOM {i+1}</text>'
                 f'<path d="M940 {y-10} q{r.randint(20,40)} -10 {r.randint(60,90)} 0 t{r.randint(60,100)} 0" stroke="{col}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    return rows
board = f'''
<rect width="{W}" height="{H}" fill="#0c0808"/>
<rect x="520" y="110" width="880" height="860" fill="#3a2414"/>
<g fill="#4a2e1a" opacity="0.6">{''.join(f'<circle cx="{r.randint(530,1390)}" cy="{r.randint(120,960)}" r="{r.randint(2,5)}"/>' for _ in range(200))}</g>
<rect x="700" y="180" width="520" height="700" fill="#d8ccb0" transform="rotate(-1.5 960 530)"/>
<g transform="rotate(-1.5 960 530)">
<text x="960" y="260" text-anchor="middle" font-family="{SERIF}" font-size="46" fill="#1a1410" letter-spacing="6">NEXT YEAR</text>
<line x1="760" y1="282" x2="1160" y2="282" stroke="#1a1410" stroke-width="3"/>
ROWS
</g>
<circle cx="960" cy="196" r="10" fill="#c02020"/>
<rect x="580" y="140" width="150" height="110" fill="#c8bc90" transform="rotate(8 650 190)"/>
<rect x="1240" y="600" width="130" height="150" fill="#b8ac80" transform="rotate(-6 1300 680)"/>
<circle cx="960" cy="40" r="16" fill="#ffe0a0"/>{glow(960, 60, 200, "#ffc070", 0.25)}
<polygon points="940,50 980,50 1400,1080 520,1080" fill="#ffd090" opacity="0.06"/>
'''
save("s8", svg(board.replace("ROWS", castlist(False))))
save("s8b", svg(board.replace("ROWS", castlist(True)) + f'<ellipse cx="900" cy="770" rx="220" ry="50" fill="#ff2a1a" opacity="0.18" filter="url(#blur30)"/>'))
