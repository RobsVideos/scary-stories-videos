"""Scenes for The Lost and Found (a night custodian, an elementary school's lost-and-found bin, and a class photo)."""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *

WARM = "#ffb54a"
RED = "#c22a2a"
PALE = "#d9dde6"
HAND = "Comic Relief, DejaVu Sans, sans-serif"

DEFS = sky("nsky", "#04060f", "#141b36", "#2c2a48") + \
    '<filter id="bb30" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="30"/></filter>' + \
    '<filter id="bb60" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="60"/></filter>' + \
    '<filter id="bb12" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="12"/></filter>' + \
    '<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a3a22"/><stop offset="1" stop-color="#2a170c"/></linearGradient>' + \
    '<linearGradient id="hallfloor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#151a22"/><stop offset="1" stop-color="#2c3340"/></linearGradient>' + \
    '<radialGradient id="beam" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffe3a8" stop-opacity="0.55"/><stop offset="1" stop-color="#ffe3a8" stop-opacity="0"/></radialGradient>' + \
    '<linearGradient id="paper" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#cfc4a6"/><stop offset="1" stop-color="#8f846a"/></linearGradient>'


def g(cx, cy, r, color, op=0.6, f="bb30"):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}" opacity="{op}" filter="url(#{f})"/>'


def lockers(x0, x1, top, bottom, col="#1c2533", line="#0c1118"):
    o = [f'<rect x="{x0}" y="{top}" width="{x1 - x0}" height="{bottom - top}" fill="{col}"/>']
    for x in range(x0, x1, 90):
        o.append(f'<rect x="{x}" y="{top}" width="90" height="{bottom - top}" fill="none" stroke="{line}" stroke-width="6"/>')
        for k in range(4):
            o.append(f'<rect x="{x + 25}" y="{top + 30 + k * 14}" width="40" height="5" fill="{line}"/>')
        o.append(f'<rect x="{x + 70}" y="{(top + bottom) / 2:.0f}" width="8" height="30" fill="#3a4556"/>')
    return "".join(o)


def bin_box(cx, base, w=520, h=300, contents=""):
    """A wooden lost-and-found bin, open top, seen slightly from above."""
    x = cx - w / 2
    return (f'<polygon points="{x - 20},{base - h} {x + w + 20},{base - h} {x + w},{base - h + 60} {x},{base - h + 60}" fill="#140b06"/>'
            f'{contents}'
            f'<rect x="{x}" y="{base - h + 50}" width="{w}" height="{h - 50}" fill="url(#wood)"/>'
            + "".join(f'<line x1="{x}" y1="{base - h + 50 + k * 62}" x2="{x + w}" y2="{base - h + 50 + k * 62}" stroke="#1a0e07" stroke-width="4"/>' for k in range(1, 4)) +
            f'<rect x="{cx - 160}" y="{base - h + 90}" width="320" height="56" fill="#d8ccaa"/>'
            f'<text x="{cx}" y="{base - h + 130}" text-anchor="middle" font-family="{SANS}" font-weight="bold" font-size="30" fill="#2a1d12" letter-spacing="3">LOST &amp; FOUND</text>')


def kid(cx, base, s=1.0, col="#2b2f3d", face="#8a7d6c", pale=False, look=False):
    """A small child for the class photo: head and shoulders."""
    fc = PALE if pale else face
    o = (f'<g transform="translate({cx} {base}) scale({s})">'
         f'<path d="M-60 0 C-60 -70 -40 -95 0 -95 C40 -95 60 -70 60 0 Z" fill="{col}"/>'
         f'<ellipse cx="0" cy="-135" rx="38" ry="44" fill="{fc}"/>'
         f'<path d="M-40 -150 C-38 -190 38 -190 40 -150 C20 -165 -20 -165 -40 -150Z" fill="#1a1410"/>')
    if pale:
        o += ('<ellipse cx="-14" cy="-138" rx="9" ry="11" fill="#050505"/><ellipse cx="14" cy="-138" rx="9" ry="11" fill="#050505"/>'
              '<path d="M-10 -110 q10 4 20 0" stroke="#4a4a52" stroke-width="3" fill="none"/>')
    else:
        o += ('<circle cx="-13" cy="-138" r="4" fill="#2a1d14"/><circle cx="13" cy="-138" r="4" fill="#2a1d14"/>'
              '<path d="M-12 -114 q12 10 24 0" stroke="#4a2a20" stroke-width="3" fill="none"/>')
    return o + '</g>'


def photo(back_row, frame_x=560, frame_y=110, fw=800, fh=640, extra=""):
    """Old class photo on a dark table, lit by a flashlight."""
    fx, fy = frame_x, frame_y
    o = [f'<rect width="{W}" height="{H}" fill="#0a0806"/>',
         g(960, 430, 520, "#ffe0a0", 0.12, "bb60"),
         f'<rect x="{fx - 20}" y="{fy - 20}" width="{fw + 40}" height="{fh + 40}" fill="#e8e0cc" transform="rotate(-2 960 430)"/>',
         f'<g transform="rotate(-2 960 430)"><rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" fill="#6d6250"/>',
         f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh * .45:.0f}" fill="#4a5060"/>',
         f'<rect x="{fx}" y="{fy + fh * .45:.0f}" width="{fw}" height="{fh * .55:.0f}" fill="#5a4c3a"/>',
         # bleachers
         f'<rect x="{fx}" y="{fy + 330}" width="{fw}" height="16" fill="#3a3024"/><rect x="{fx}" y="{fy + 500}" width="{fw}" height="16" fill="#3a3024"/>']
    o.append(back_row)
    # middle row
    for k, x in enumerate(range(fx + 70, fx + fw, 110)):
        o.append(kid(x, fy + 510, 0.78, ["#2b3550", "#4a2a2a", "#2f3d2c", "#3d3350"][k % 4]))
    # front row
    for k, x in enumerate(range(fx + 120, fx + fw - 40, 120)):
        o.append(kid(x, fy + fh, 0.85, ["#4a2a2a", "#2b3550", "#3d3350", "#2f3d2c"][k % 4]))
    o.append(f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" fill="#c9a86a" opacity="0.18"/>')
    o.append(extra + '</g>')
    o.append(f'<circle cx="960" cy="430" r="700" fill="none" stroke="#000" stroke-width="500" opacity="0.55" filter="url(#bb60)"/>')
    return "".join(o)


def back_row(boy_x=None, me=True, others=True, me_x=1060):
    fx, fy = 560, 110
    o = []
    if others:
        for k, x in enumerate(range(fx + 100, fx + 760, 105)):
            if abs(x - me_x) < 50 or (boy_x and abs(x - boy_x) < 50):
                continue
            o.append(kid(x, fy + 345, 0.72, ["#3d3350", "#2f3d2c", "#2b3550", "#4a2a2a"][k % 4]))
    if me:
        o.append(kid(me_x, fy + 345, 0.72, "#7a1f1f"))  # me, red sweater
    if boy_x:
        o.append(kid(boy_x, fy + 345, 0.72, "#15171d", pale=True))
    return "".join(o)


# S1 — the old elementary school at night
win = ""
for r, y in enumerate((470, 600)):
    for k, x in enumerate(range(560, 1400, 120)):
        if (r, k) == (1, 3):
            win += lit_window(x, y, 70, 80, WARM, "#0a0c16")
        else:
            win += f'<rect x="{x}" y="{y}" width="70" height="80" fill="#151b2e"/><line x1="{x + 35}" y1="{y}" x2="{x + 35}" y2="{y + 80}" stroke="#0a0c16" stroke-width="5"/>'
save("s1", svg(f'''
<rect width="{W}" height="{H}" fill="url(#nsky)"/>
{stars(150, 500)}
{moon(1340, 200, 70)}
<path d="M0 800 C400 780 1500 790 1920 785 L1920 1080 L0 1080Z" fill="#11131f"/>
<rect x="500" y="420" width="940" height="370" fill="#0a0c16"/>
<polygon points="480,425 960,360 1460,425" fill="#0a0c16"/>
<rect x="890" y="250" width="140" height="140" fill="#0a0c16"/>
<polygon points="870,255 960,180 1050,255" fill="#0a0c16"/>
<path d="M930 330 v-40 a30 30 0 0 1 60 0 v40z" fill="#1c2238"/>
<path d="M945 300 a15 15 0 0 1 30 0 v10 h-30z" fill="#05060b"/>
{win}
<rect x="900" y="680" width="120" height="110" fill="#05060b"/>
<line x1="960" y1="680" x2="960" y2="790" stroke="#141a2a" stroke-width="4"/>
{g(960, 660, 40, WARM, 0.5, "bb12")}<circle cx="960" cy="660" r="7" fill="#ffe1a8"/>
<rect x="300" y="380" width="8" height="420" fill="#05060b"/><circle cx="304" cy="378" r="8" fill="#05060b"/>
{dead_tree(1600, 800, 380)}
<g stroke="#05060b" stroke-width="6" fill="none"><path d="M1480 800 v-120 h120 v120 M1480 700 h120"/><path d="M1500 740 l30 -60 l30 60"/></g>
{fog(800, op=0.15)}
{grass(1080, 260, "#07080e", (18, 44))}
''', DEFS))

# S2 — dark hallway, the lost-and-found bin with mittens and lunchboxes
contents = (f'<path d="M760 560 q40 -40 80 -10 q30 30 -10 40z" fill="#3a4a7a"/>'
            f'<path d="M1080 555 q30 -50 70 -20 q20 30 -20 35z" fill="#6a3a5a"/>'
            f'<rect x="870" y="520" width="150" height="90" rx="12" fill="#2f6a4a" transform="rotate(-8 945 565)"/>'
            f'<path d="M905 520 q40 -40 80 0" stroke="#1f3a2a" stroke-width="10" fill="none" transform="rotate(-8 945 565)"/>'
            f'<path d="M1000 560 q60 -30 110 0" stroke="#7a6a3a" stroke-width="22" fill="none"/>')
save("s2", svg(f'''
<rect width="{W}" height="{H}" fill="#07090e"/>
{lockers(0, 1920, 170, 720)}
<rect x="0" y="0" width="{W}" height="170" fill="#0b0f16"/>
<rect x="0" y="720" width="{W}" height="360" fill="url(#hallfloor)"/>
<g stroke="#0a0d12" stroke-width="3" opacity="0.7">{"".join(f'<line x1="{x}" y1="720" x2="{x * 1.6 - 576:.0f}" y2="1080"/>' for x in range(0, 1921, 160))}<line x1="0" y1="850" x2="1920" y2="850"/></g>
<ellipse cx="960" cy="640" rx="520" ry="360" fill="url(#beam)"/>
{bin_box(960, 860, contents=contents)}
<ellipse cx="960" cy="880" rx="330" ry="30" fill="#000" opacity="0.6"/>
<path d="M650 820 q-30 30 10 50 q40 10 30 -30z" fill="#4a2a3a"/>
<polygon points="1700,1080 1920,860 1920,1080" fill="#000" opacity="0.6"/>
{fog(900, "#8090b0", 0.08)}
''', DEFS))

# S3 — the red scarf, initials stitched in the corner
save("s3", svg(f'''
<rect width="{W}" height="{H}" fill="#120a06"/>
<rect x="0" y="0" width="{W}" height="{H}" fill="url(#wood)" opacity="0.5"/>
<g stroke="#1a0e07" stroke-width="5" opacity="0.7">{"".join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(120, 1080, 160))}</g>
<ellipse cx="960" cy="540" rx="640" ry="420" fill="url(#beam)"/>
<path d="M560 300 C700 260 860 360 960 330 C1080 300 1240 260 1380 320 L1420 520 C1300 480 1150 560 1000 540 C860 520 720 600 600 560 Z" fill="#8f1d1d"/>
<path d="M600 560 C720 600 860 520 1000 540 C1050 620 1060 720 1020 820 L880 840 C900 740 880 650 860 600 C780 610 680 620 600 560Z" fill="#a52424"/>
<g stroke="#6e1414" stroke-width="4" fill="none" opacity="0.8">{"".join(f'<path d="M{x} {300 + (x - 560) * 0.05:.0f} q10 120 20 240"/>' for x in range(590, 1400, 34))}</g>
<g stroke="#e6c46a" stroke-width="3">{"".join(f'<line x1="{880 + k * 20}" y1="840" x2="{876 + k * 20}" y2="890"/>' for k in range(8))}</g>
<rect x="910" y="680" width="90" height="70" fill="#a52424"/>
<text x="955" y="735" text-anchor="middle" font-family="{SERIF}" font-weight="bold" font-size="46" fill="#f2e6c8" stroke="#f2e6c8" stroke-dasharray="6 4" stroke-width="1">R.M.</text>
{g(955, 715, 90, "#ffd9a0", 0.18)}
''', DEFS))

# S4 — library card and class photo left in the bin
save("s4", svg(f'''
<rect width="{W}" height="{H}" fill="#07090e"/>
{lockers(0, 1920, 0, 360)}
<ellipse cx="960" cy="620" rx="620" ry="420" fill="url(#beam)"/>
<polygon points="440,430 1480,430 1560,1080 360,1080" fill="#2a170c"/>
<polygon points="480,460 1440,460 1500,1080 420,1080" fill="#1a0e07"/>
<g transform="rotate(-10 760 700)">
<rect x="600" y="600" width="320" height="200" rx="10" fill="#d9cfa8"/>
<rect x="600" y="600" width="320" height="46" rx="10" fill="#2f5a8a"/>
<g stroke="#8a7f62" stroke-width="3">{"".join(f'<line x1="620" y1="{y}" x2="900" y2="{y}"/>' for y in range(680, 790, 26))}</g>
<path d="M630 700 q30 -14 60 0 q30 14 60 -6" stroke="#2a2a5a" stroke-width="4" fill="none"/>
</g>
<g transform="rotate(7 1180 700)">
<rect x="980" y="540" width="400" height="320" fill="#e8e0cc"/>
<rect x="1000" y="560" width="360" height="280" fill="#5a5448"/>
<rect x="1000" y="560" width="360" height="110" fill="#4a5060"/>
{"".join(kid(x, 680, 0.36, "#2b3550") for x in range(1030, 1350, 46))}
{"".join(kid(x, 760, 0.38, "#4a2a2a") for x in range(1040, 1350, 52))}
{"".join(kid(x, 840, 0.4, "#2f3d2c") for x in range(1050, 1340, 58))}
<rect x="1000" y="560" width="360" height="280" fill="#c9a86a" opacity="0.2"/>
</g>
{g(960, 700, 120, "#ffd9a0", 0.12)}
<polygon points="360,1080 1560,1080 1920,1080 1920,980 0,980 0,1080" fill="#000" opacity="0.35"/>
''', DEFS))

# S5 — the class photo: me in the back row, a pale boy two spots away
save("s5", svg(photo(back_row(boy_x=1270)), DEFS))
# S5b — the boy right next to me
save("s5b", svg(photo(back_row(boy_x=1150, me_x=1060)), DEFS))
# S6 — back row empty
empty = ""
save("s6", svg(photo(empty), DEFS))

# S7 — long hallway, lights going off one by one, small figure at the far end
lights = ""
for k in range(6):
    y = 70 + k * 30; half = 420 - k * 62
    on = k < 2
    col = "#e8f0ff" if on else "#1a2030"
    lights += f'<rect x="{960 - half * .35:.0f}" y="{y}" width="{half * .7:.0f}" height="{18 - k * 2}" fill="{col}"/>'
    if on:
        lights += g(960, y + 40, 200 - k * 40, "#cfdcff", 0.25)
save("s7", svg(f'''
<rect width="{W}" height="{H}" fill="#05070b"/>
<polygon points="0,0 820,380 820,640 0,1080" fill="#121822"/>
<polygon points="1920,0 1100,380 1100,640 1920,1080" fill="#121822"/>
<polygon points="0,1080 820,640 1100,640 1920,1080" fill="#1a202a"/>
<g stroke="#0a0e14" stroke-width="5">{"".join(f'<line x1="{x}" y1="{380 - (820 - x) * 380 / 820:.0f}" x2="{x}" y2="{640 + (820 - x) * 440 / 820:.0f}"/>' for x in range(120, 820, 90))}
{"".join(f'<line x1="{1920 - x + 920 - 0}" y1="{380 - (820 - x) * 380 / 820:.0f}" x2="{1920 - x + 920 - 0}" y2="{640 + (820 - x) * 440 / 820:.0f}"/>' for x in range(120, 820, 90) if False)}</g>
<g stroke="#0a0e14" stroke-width="5">{"".join(f'<line x1="{1920 - x}" y1="{380 - (820 - x) * 380 / 820:.0f}" x2="{1920 - x}" y2="{640 + (820 - x) * 440 / 820:.0f}"/>' for x in range(120, 820, 90))}</g>
<rect x="820" y="380" width="280" height="260" fill="#020305"/>
{lights}
<polygon points="0,1080 500,820 1420,820 1920,1080" fill="#cfdcff" opacity="0.06"/>
<g fill="#000">
<ellipse cx="960" cy="520" rx="28" ry="32"/>
<path d="M928 650 L932 570 C932 550 988 550 988 570 L992 650Z"/>
</g>
<ellipse cx="960" cy="522" rx="22" ry="26" fill="{PALE}" opacity="0.85"/>
<ellipse cx="951" cy="520" rx="5" ry="7" fill="#000"/><ellipse cx="969" cy="520" rx="5" ry="7" fill="#000"/>
{g(960, 560, 70, PALE, 0.15)}
<rect x="1250" y="430" width="70" height="260" fill="#0a0c12" transform="skewY(14)"/>
<rect x="580" y="430" width="70" height="260" fill="#0a0c12" transform="skewY(-14) translate(0 300)"/>
{fog(700, "#7080a0", 0.08)}
''', DEFS))

# S8 — the paper tag pinned to my back
save("s8", svg(f'''
<rect width="{W}" height="{H}" fill="#06070a"/>
<ellipse cx="960" cy="560" rx="560" ry="420" fill="url(#beam)" opacity="0.6"/>
<path d="M520 1080 C520 760 560 420 700 340 C800 290 1120 290 1220 340 C1360 420 1400 760 1400 1080Z" fill="#26324a"/>
<path d="M700 340 C800 290 1120 290 1220 340 C1180 380 1100 400 960 400 C820 400 740 380 700 340Z" fill="#1a2234"/>
<path d="M800 310 C860 220 1060 220 1120 310 C1080 330 840 330 800 310Z" fill="#1a1612"/>
<line x1="960" y1="400" x2="960" y2="1080" stroke="#1a2234" stroke-width="6"/>
<g transform="rotate(-6 960 620)">
<polygon points="860,520 1080,520 1100,560 1100,740 860,740" fill="url(#paper)"/>
<circle cx="1080" cy="560" r="10" fill="#26324a"/>
<path d="M1080 560 C1120 540 1140 500 1110 470" stroke="#d8ccaa" stroke-width="3" fill="none"/>
<line x1="880" y1="600" x2="1060" y2="600" stroke="#7a6e54" stroke-width="2"/>
<text x="968" y="650" text-anchor="middle" font-family="{HAND}" font-size="52" fill="{RED}" font-weight="bold">FOUND</text>
<path d="M890 690 q20 -14 40 0 t40 0 t40 0 t40 0" stroke="#2a2418" stroke-width="5" fill="none"/>
<rect x="940" y="510" width="40" height="26" rx="4" fill="#bfc4cc"/>
</g>
{g(980, 630, 160, "#ffd9a0", 0.14)}
<path d="M300 1080 C320 900 380 820 420 800" stroke="#000" stroke-width="60" fill="none" opacity="0.6" filter="url(#bb12)"/>
''', DEFS))
