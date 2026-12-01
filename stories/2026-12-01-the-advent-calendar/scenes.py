"""Scenes for The Advent Calendar."""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *

WOOD_DEFS = '''
<linearGradient id="wood" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="#3a1c12"/><stop offset="0.5" stop-color="#5a2e1a"/><stop offset="1" stop-color="#341810"/></linearGradient>
<linearGradient id="wallpaper" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#12080a"/><stop offset="1" stop-color="#2a1012"/></linearGradient>
<linearGradient id="morning" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="#3c4a5e"/><stop offset="0.6" stop-color="#1e2430"/><stop offset="1" stop-color="#11141b"/></linearGradient>
<linearGradient id="nightp" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#070b1c"/><stop offset="0.6" stop-color="#1a2547"/><stop offset="1" stop-color="#34406a"/></linearGradient>
<clipPath id="pclip"><rect x="600" y="170" width="720" height="740"/></clipPath>
'''


def candle(x, base, h=150, lit=True):
    o = [f'<rect x="{x - 22}" y="{base - h}" width="44" height="{h}" rx="4" fill="#d9c9a6"/>',
         f'<rect x="{x + 8}" y="{base - h}" width="14" height="{h}" fill="#b8a684" opacity="0.6"/>',
         f'<path d="M{x - 22} {base - h + 4} q 8 30 0 50" stroke="#efe2c4" stroke-width="7" fill="none"/>',
         f'<line x1="{x}" y1="{base - h}" x2="{x}" y2="{base - h - 18}" stroke="#1a0f0a" stroke-width="4"/>']
    if lit:
        o += [glow(x, base - h - 40, 120, "#ffb54a", 0.45),
              f'<path d="M{x} {base - h - 70} C{x + 16} {base - h - 40} {x + 12} {base - h - 16} {x} {base - h - 14} C{x - 12} {base - h - 16} {x - 16} {base - h - 40} {x} {base - h - 70}Z" fill="#ffd27a"/>',
              f'<ellipse cx="{x}" cy="{base - h - 30}" rx="6" ry="12" fill="#fff4d0"/>']
    return "".join(o)


def calendar(mode="night", opened=(), glow24=False, empty_inside=False):
    """Wooden house-shaped advent calendar, x 640..1280, roof peak y 110, base y 900."""
    o = []
    # cabinet body + roof
    o.append('<polygon points="610,300 960,96 1310,300" fill="#2a120c"/>')
    o.append('<polygon points="640,300 960,120 1280,300" fill="url(#wood)"/>')
    o.append('<rect x="640" y="300" width="640" height="600" fill="url(#wood)"/>')
    o.append('<rect x="640" y="300" width="640" height="600" fill="none" stroke="#1e0d08" stroke-width="10"/>')
    # snow on roof edge
    o.append('<path d="M612 300 L960 98 L1308 300 L1290 312 Q1240 296 1200 318 Q1150 300 1100 322 L960 140 L820 322 Q770 300 720 318 Q680 298 630 312Z" fill="#e8e4dc" opacity="0.85"/>')
    # star on top
    o.append('<polygon points="960,40 972,74 1008,74 979,95 990,130 960,108 930,130 941,95 912,74 948,74" fill="#c9a23a"/>')
    # round window in gable
    o.append('<circle cx="960" cy="225" r="42" fill="#1a0b07"/><circle cx="960" cy="225" r="42" fill="none" stroke="#7a4a22" stroke-width="6"/>')
    # door grid 4 cols x 5 rows (1..20) + wide door 21-24 row -> simplify: 4x5 + one big door 24
    n = 1
    for r in range(5):
        for c in range(4):
            x = 672 + c * 150; y = 330 + r * 100
            if n in opened:
                inner = "#e9e1cc" if empty_inside else "#1c2747"
                o.append(f'<rect x="{x}" y="{y}" width="126" height="80" fill="{inner}"/>')
                if empty_inside:
                    o.append(f'<rect x="{x}" y="{y}" width="126" height="80" fill="#8fa0b8" opacity="0.25"/>')
                # opened flap
                o.append(f'<polygon points="{x},{y} {x - 34},{y + 8} {x - 34},{y + 72} {x},{y + 80}" fill="#6e3a1f"/>')
            else:
                o.append(f'<rect x="{x}" y="{y}" width="126" height="80" fill="#4a2414"/>')
                o.append(f'<rect x="{x + 6}" y="{y + 6}" width="114" height="68" fill="none" stroke="#7a4a22" stroke-width="3"/>')
                o.append(f'<text x="{x + 63}" y="{y + 54}" text-anchor="middle" font-family="{SERIF}" font-size="34" fill="#c9a86a">{n}</text>')
                o.append(f'<circle cx="{x + 112}" cy="{y + 40}" r="4" fill="#c9a23a"/>')
            n += 1
    # big door 24 at bottom
    x, y = 820, 832
    if 24 in opened:
        o.append(f'<rect x="{x}" y="{y}" width="280" height="62" fill="{"#e9e1cc" if empty_inside else "#1c2747"}"/>')
        o.append(f'<polygon points="{x},{y} {x - 40},{y + 6} {x - 40},{y + 56} {x},{y + 62}" fill="#6e3a1f"/>')
    else:
        o.append(f'<rect x="{x}" y="{y}" width="280" height="62" fill="#5a1414"/>')
        o.append(f'<rect x="{x + 6}" y="{y + 6}" width="268" height="50" fill="none" stroke="#a8323a" stroke-width="3"/>')
        o.append(f'<text x="960" y="{y + 46}" text-anchor="middle" font-family="{SERIF}" font-size="38" fill="#e2c27a">24</text>')
    if glow24:
        o.append(f'<rect x="{x - 4}" y="{y - 4}" width="288" height="70" fill="none" stroke="#ff3b2f" stroke-width="6" opacity="0.9"/>')
        o.append(glow(960, y + 30, 160, "#ff2a1a", 0.35))
    return "".join(o)


def room_bg(mode="night"):
    if mode == "morning":
        o = [f'<rect width="{W}" height="{H}" fill="url(#morning)"/>',
             '<rect x="40" y="120" width="360" height="560" fill="#7f93ad" opacity="0.55"/>',
             '<rect x="40" y="120" width="360" height="560" fill="#b9c8dc" opacity="0.4" filter="url(#blur30)"/>',
             '<line x1="220" y1="120" x2="220" y2="680" stroke="#11141b" stroke-width="12"/>',
             '<line x1="40" y1="400" x2="400" y2="400" stroke="#11141b" stroke-width="12"/>',
             '<polygon points="400,120 1100,560 1100,700 400,680" fill="#a9bdd6" opacity="0.08" filter="url(#blur30)"/>']
    else:
        o = [f'<rect width="{W}" height="{H}" fill="url(#wallpaper)"/>']
        o += [f'<path d="M{x} 0 v900" stroke="#3a1418" stroke-width="2" opacity="0.5"/>' for x in range(0, W, 80)]
        o += [f'<circle cx="{x + 40}" cy="{y}" r="5" fill="#4a1a1e" opacity="0.6"/>' for x in range(0, W, 80) for y in range(60, 900, 120)]
    # mantel
    top = "#2c1a12" if mode == "morning" else "#1a0c08"
    o.append(f'<rect x="380" y="900" width="1160" height="40" fill="{top}"/>')
    o.append(f'<rect x="420" y="940" width="1080" height="140" fill="#100806"/>')
    o.append('<rect x="640" y="960" width="640" height="120" fill="#050303"/>')
    return "".join(o)


def garland(y=900):
    o = [f'<path d="M380 {y} Q520 {y + 60} 660 {y} Q800 {y + 60} 960 {y} Q1120 {y + 60} 1260 {y} Q1400 {y + 60} 1540 {y}" stroke="#0f2414" stroke-width="26" fill="none"/>']
    for i, x in enumerate(range(430, 1540, 110)):
        o.append(f'<circle cx="{x}" cy="{y + 30 + (i % 2) * 6}" r="11" fill="#8c1c1c"/>')
    return "".join(o)


def painting(inner, mode="night"):
    """Close-up of one open calendar door: wooden surround, flap open on the left, a tiny painting inside."""
    o = [f'<rect width="{W}" height="{H}" fill="#1a0b07"/>',
         f'<rect width="{W}" height="{H}" fill="url(#wood)" opacity="0.6"/>']
    # wood grain
    o += [f'<path d="M0 {y} C500 {y + 20} 1300 {y - 20} 1920 {y + 10}" stroke="#2a120a" stroke-width="3" fill="none" opacity="0.6"/>' for y in range(40, 1080, 55)]
    # painting area
    o.append(f'<g clip-path="url(#pclip)">{inner}</g>')
    o.append('<rect x="600" y="170" width="720" height="740" fill="none" stroke="#120604" stroke-width="18"/>')
    o.append('<rect x="582" y="152" width="756" height="776" fill="none" stroke="#7a4a22" stroke-width="8"/>')
    # paper texture
    o.append('<rect x="600" y="170" width="720" height="740" fill="#d8c8a0" opacity="0.06"/>')
    # opened flap on the left (perspective)
    o.append('<polygon points="582,152 400,200 400,880 582,928" fill="#5a2e1a"/>')
    o.append('<polygon points="560,170 420,210 420,870 560,910" fill="none" stroke="#7a4a22" stroke-width="5"/>')
    o.append('<circle cx="430" cy="540" r="10" fill="#c9a23a"/>')
    # warm candle light from the right
    o.append(glow(1600, 300, 260, "#ffb54a", 0.18))
    return "".join(o)


def snowy_road(shape_at=None, shape_h=0):
    o = ['<rect x="600" y="170" width="720" height="740" fill="url(#nightp)"/>', stars(40, 560, 0.8).replace('cx="', 'data-x="').replace('data-x="', 'cx="')]
    o.append('<circle cx="1180" cy="290" r="44" fill="#efe6cc"/><circle cx="1180" cy="290" r="90" fill="#efe6cc" opacity="0.15" filter="url(#blur30)"/>')
    o.append('<path d="M600 600 C800 560 1000 590 1320 570 L1320 910 L600 910Z" fill="#c9d2e6"/>')
    o.append('<path d="M600 700 C800 680 1100 690 1320 660 L1320 910 L600 910Z" fill="#dfe6f2"/>')
    # road narrowing to horizon
    o.append('<polygon points="940,585 980,585 1160,910 760,910" fill="#9aa6c0"/>')
    o.append('<polygon points="955,585 965,585 990,910 930,910" fill="#b6c0d6" opacity="0.6"/>')
    # fence posts
    for i in range(7):
        t = i / 6; x = 930 - t * 260; y = 590 + t * 300; h = 14 + t * 60
        o.append(f'<rect x="{x:.0f}" y="{y - h:.0f}" width="{3 + t * 10:.0f}" height="{h:.0f}" fill="#20283f"/>')
    # pine trees
    for x, s in ((680, 1.0), (760, 0.6), (1240, 1.1), (1150, 0.55)):
        o.append(f'<polygon points="{x},{600 - 200 * s} {x - 60 * s},{600} {x + 60 * s},{600}" fill="#141c30"/>')
    if shape_at:
        x, y = shape_at
        o.append(figure(x, y, shape_h, "#05060c"))
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{shape_h * .12:.0f}" ry="{shape_h * .02 + 2:.0f}" fill="#000" opacity="0.4"/>')
    return "".join(o)


scenes = {}

# s1 — the calendar on the mantel, candles lit
scenes["s1"] = svg(room_bg() + glow(960, 500, 420, "#ff9a3a", 0.12) + calendar() + garland() +
                   candle(585, 900, 170) + candle(1335, 900, 130) +
                   '', WOOD_DEFS)

# s2 — grandmother's note in front of the calendar
note = ('<g transform="rotate(-6 960 760)">'
        '<rect x="700" y="600" width="520" height="330" fill="#e6d9b8"/>'
        '<rect x="700" y="600" width="520" height="330" fill="#a88a52" opacity="0.18"/>'
        '<path d="M700 600 h520 v330 h-520z" fill="none" stroke="#b39a68" stroke-width="3"/>' +
        "".join(f'<path d="M740 {y} c 30 -14 50 12 80 0 s 50 -12 80 2 s 60 10 90 -4 s 50 12 80 0 s 40 -8 {50 + (y % 3) * 10} 4" stroke="#2a2030" stroke-width="4" fill="none" opacity="0.8"/>' for y in range(660, 880, 46)) +
        '<path d="M760 890 c 40 -30 60 20 100 -10" stroke="#2a2030" stroke-width="4" fill="none"/></g>')
scenes["s2"] = svg(room_bg() + '<g transform="translate(960 470) scale(0.7) translate(-960 -500)" opacity="0.75">' + calendar() + '</g>' +
                   candle(1300, 900, 150) + glow(1180, 700, 300, "#ffb54a", 0.15) +
                   '<rect x="380" y="880" width="1160" height="200" fill="#1a0c08"/>' + note, WOOD_DEFS)

# s3 / s3b — the painting behind door one / door two
scenes["s3"] = svg(painting(snowy_road()), WOOD_DEFS)
scenes["s3b"] = svg(painting(snowy_road((962, 650), 90)), WOOD_DEFS)

# s4 — the shape on a porch that looks like mine
porch = ('<rect x="600" y="170" width="720" height="740" fill="url(#nightp)"/>' + stars(30, 400, 0.7) +
         '<rect x="600" y="760" width="720" height="150" fill="#d6deee"/>'
         '<polygon points="640,420 960,240 1280,420" fill="#141a2c"/>'
         '<rect x="680" y="420" width="560" height="360" fill="#1d2438"/>'
         '<rect x="640" y="690" width="640" height="24" fill="#2b3350"/>'
         '<rect x="660" y="714" width="22" height="80" fill="#141a2c"/><rect x="1238" y="714" width="22" height="80" fill="#141a2c"/>'
         + lit_window(740, 480, 110, 130, "#ffb54a", "#141a2c") +
         '<rect x="1060" y="470" width="130" height="220" fill="#0b0e18"/><circle cx="1170" cy="585" r="6" fill="#c9a23a"/>'
         '<rect x="1068" y="478" width="114" height="60" fill="#2b3350" opacity="0.6"/>' +
         figure(990, 692, 250, "#030308") + eyes(990, 478, 16, 4))
scenes["s4"] = svg(painting(porch), WOOD_DEFS)

# s5 — door eleven: my front door, standing open
open_door = ('<rect x="600" y="170" width="720" height="740" fill="#1b2236"/>'
             '<rect x="600" y="170" width="720" height="740" fill="url(#nightp)" opacity="0.4"/>'
             '<rect x="760" y="250" width="400" height="660" fill="#0e1220"/>'
             '<rect x="790" y="280" width="340" height="630" fill="#000"/>'
             '<polygon points="1130,280 1290,240 1290,910 1130,910" fill="#5a1a1a"/>'
             '<rect x="1150" y="300" width="110" height="200" fill="none" stroke="#3a0e0e" stroke-width="5"/>'
             '<circle cx="1160" cy="600" r="8" fill="#c9a23a"/>'
             '<polygon points="790,910 1130,910 1320,910 600,910" fill="#d6deee"/>'
             '<path d="M790 910 Q960 860 1130 910Z" fill="#e8eef8" opacity="0.8"/>' +
             "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#e8eef8" opacity="0.8"/>' for x, y in ((820, 400), (900, 520), (1000, 350), (1080, 640), (860, 720), (960, 600), (1040, 800)))
             + '<rect x="790" y="280" width="340" height="630" fill="#ff3b2f" opacity="0.04"/>')
scenes["s5"] = svg(painting(open_door), WOOD_DEFS)

# s6 — reaching for door 24 in the dark
hand = ('<path d="M1400 1080 C1300 980 1190 950 1120 930 C1090 920 1070 905 1080 895 C1095 885 1130 892 1160 900 '
        'L1060 880 C1040 876 1036 858 1056 854 L1170 868 L1080 840 C1060 834 1062 816 1084 818 L1190 846 '
        'L1110 818 C1092 810 1098 794 1118 798 L1220 830 C1260 830 1300 850 1340 880 L1500 1000 L1500 1080Z" fill="#0a0506"/>'
        '<path d="M1060 880 C1040 876 1036 858 1056 854 L1100 859" stroke="#ff6a4a" stroke-width="3" fill="none" opacity="0.5"/>')
scenes["s6"] = svg(room_bg() + '<g transform="translate(960 640) scale(1.25) translate(-960 -640)">' +
                   calendar(opened=range(1, 12), glow24=True) + '</g>' + candle(330, 900, 90, lit=False) +
                   '<rect width="1920" height="1080" fill="#000" opacity="0.25"/>' + hand, WOOD_DEFS)

# s7 — door 24: my bedroom, me asleep, something tall bending over
bedroom = ('<rect x="600" y="170" width="720" height="740" fill="#10142a"/>'
           '<rect x="1130" y="240" width="140" height="200" fill="#2a3560"/>'
           '<rect x="1130" y="240" width="140" height="200" fill="#6d80b8" opacity="0.35" filter="url(#blur8)"/>'
           '<line x1="1200" y1="240" x2="1200" y2="440" stroke="#10142a" stroke-width="6"/>'
           '<polygon points="1130,440 1270,440 1100,760 760,760" fill="#6d80b8" opacity="0.08"/>'
           '<rect x="600" y="760" width="720" height="150" fill="#1a1f38"/>'
           '<rect x="650" y="640" width="520" height="130" rx="10" fill="#2a3150"/>'
           '<rect x="650" y="560" width="26" height="210" fill="#1a1f38"/>'
           '<ellipse cx="720" cy="630" rx="50" ry="26" fill="#d8dceb"/>'
           '<path d="M690 620 C700 590 760 590 770 618" fill="#2a1a14"/>'
           '<ellipse cx="740" cy="625" rx="22" ry="20" fill="#c9a88a"/>'
           '<path d="M720 650 C800 610 1000 615 1150 650 L1150 700 L720 700Z" fill="#7a2a36"/>'
           '<path d="M960 910 L955 420 C952 330 900 280 860 300 C820 320 790 380 770 470" stroke="#020205" stroke-width="64" fill="none" stroke-linecap="round"/>'
           '<ellipse cx="770" cy="500" rx="40" ry="52" fill="#020205"/>'
           '<path d="M900 330 C860 420 820 520 790 600" stroke="#020205" stroke-width="18" fill="none" stroke-linecap="round"/>'
           '<path d="M990 360 C1010 460 1020 560 1040 640" stroke="#020205" stroke-width="18" fill="none" stroke-linecap="round"/>'
           '<path d="M790 600 l-14 30 m14 -30 l2 34 m-2 -34 l18 26" stroke="#020205" stroke-width="7" stroke-linecap="round"/>'
           + eyes(768, 512, 18, 4))
scenes["s7"] = svg(painting(bedroom), WOOD_DEFS)

# s9 — morning: every door open, every painting empty
scenes["s9"] = svg(room_bg("morning") + calendar(mode="morning", opened=range(1, 25), empty_inside=True) +
                   garland().replace("#8c1c1c", "#5a2a2a") + candle(590, 900, 60, lit=False) + candle(1330, 900, 40, lit=False) +
                   '<path d="M590 820 C580 780 610 760 600 720" stroke="#8a93a6" stroke-width="5" fill="none" opacity="0.5" filter="url(#blur8)"/>' +
                   fog(700, "#9fb0c8", 0.08), WOOD_DEFS)

for k, v in scenes.items():
    save(k, v)
