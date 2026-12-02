"""Scenes for The Blue Ring."""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *

BLUE = "#3fa9ff"

DEFS = '''
<linearGradient id="kwall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c0e18"/><stop offset="1" stop-color="#1a1c2a"/></linearGradient>
<linearGradient id="counter" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2c38"/><stop offset="1" stop-color="#14151d"/></linearGradient>
<linearGradient id="city" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070a18"/><stop offset="0.7" stop-color="#1b2140"/><stop offset="1" stop-color="#3a2a44"/></linearGradient>
<linearGradient id="bwall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#090a12"/><stop offset="1" stop-color="#141522"/></linearGradient>
<linearGradient id="spk" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0d0e14"/><stop offset="0.45" stop-color="#2b2e3a"/><stop offset="1" stop-color="#0b0c11"/></linearGradient>
<pattern id="mesh" width="10" height="10" patternUnits="userSpaceOnUse"><circle cx="5" cy="5" r="1.6" fill="#000" opacity="0.45"/></pattern>
<linearGradient id="hallg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b0b12"/><stop offset="1" stop-color="#191823"/></linearGradient>
'''


def speaker(cx, base, w=180, h=200, lit=0.0, spin=False):
    """Cylindrical smart speaker standing on a surface at y=base."""
    top = base - h
    o = [f'<ellipse cx="{cx}" cy="{base}" rx="{w/2+30}" ry="16" fill="#000" opacity="0.5" filter="url(#blur8)"/>',
         f'<path d="M{cx-w/2} {top} L{cx-w/2} {base} A{w/2} {w*0.09} 0 0 0 {cx+w/2} {base} L{cx+w/2} {top}Z" fill="url(#spk)"/>',
         f'<path d="M{cx-w/2} {top+h*0.12} L{cx-w/2} {base} A{w/2} {w*0.09} 0 0 0 {cx+w/2} {base} L{cx+w/2} {top+h*0.12}Z" fill="url(#mesh)"/>',
         f'<ellipse cx="{cx}" cy="{top}" rx="{w/2}" ry="{w*0.13}" fill="#22242f"/>',
         f'<ellipse cx="{cx}" cy="{top}" rx="{w/2-8}" ry="{w*0.13-5}" fill="#15161e"/>']
    if lit:
        o.append(f'<ellipse cx="{cx}" cy="{top}" rx="{w/2-6}" ry="{w*0.13-4}" fill="none" stroke="{BLUE}" stroke-width="{max(4, w*0.04):.0f}" opacity="{lit}"/>')
        o.append(f'<ellipse cx="{cx}" cy="{top}" rx="{w/2+10}" ry="{w*0.13+10}" fill="none" stroke="{BLUE}" stroke-width="{w*0.1:.0f}" opacity="{lit*0.6}" filter="url(#blur8)"/>')
        o.append(glow(cx, top, w * 1.4, BLUE, 0.22 * lit))
        if spin:
            o.append(f'<path d="M{cx-w/2+6} {top} A{w/2-6} {w*0.13-4} 0 0 0 {cx} {top+w*0.13-4}" fill="none" stroke="#e8f6ff" stroke-width="{max(6, w*0.05):.0f}" stroke-linecap="round"/>')
    return "".join(o)


def kitchen(lit=0.0, note=False):
    o = [f'<rect width="{W}" height="{H}" fill="url(#kwall)"/>',
         # window with city at night
         '<rect x="1180" y="130" width="520" height="440" fill="url(#city)"/>',
         stars(40, 300, 0.5)[:0]]
    bl = []
    for i, (x, w, h) in enumerate([(1180, 70, 200), (1260, 90, 300), (1360, 60, 160), (1430, 110, 260), (1550, 70, 210), (1630, 80, 320)]):
        bl.append(f'<rect x="{x}" y="{570-h}" width="{w}" height="{h}" fill="#0a0b14"/>')
        for k in range(8):
            if (i * 7 + k * 3) % 4 == 0:
                bl.append(f'<rect x="{x+10+(k%3)*18}" y="{580-h+20+k*22}" width="8" height="10" fill="#ffbf5a" opacity="0.8"/>')
    o.append('<svg x="1180" y="130" width="520" height="440" viewBox="1180 130 520 440">' + "".join(bl) + '</svg>')
    o.append('<rect x="1180" y="130" width="520" height="440" fill="none" stroke="#06070c" stroke-width="18"/><line x1="1440" y1="130" x2="1440" y2="570" stroke="#06070c" stroke-width="10"/>')
    # cabinets
    o.append('<rect x="160" y="80" width="880" height="300" fill="#10121b"/>' + "".join(f'<rect x="{x}" y="100" width="200" height="260" fill="none" stroke="#06070c" stroke-width="6"/><rect x="{x+170}" y="300" width="8" height="40" fill="#3a3d4c"/>' for x in (180, 400, 620, 840)[:4]))
    # counter
    o.append('<rect x="0" y="700" width="1920" height="40" fill="#3a3c4a"/><rect x="0" y="740" width="1920" height="340" fill="url(#counter)"/>')
    o.append("".join(f'<rect x="{x}" y="770" width="300" height="280" fill="none" stroke="#0b0c12" stroke-width="6"/>' for x in range(60, 1900, 330)))
    # fridge-ish mug, plant
    o.append('<rect x="560" y="620" width="70" height="80" rx="8" fill="#1c1e28"/><path d="M630 640 q30 0 30 25 q0 25 -30 25" fill="none" stroke="#1c1e28" stroke-width="10"/>')
    o.append('<rect x="1300" y="640" width="80" height="60" fill="#1d1a20"/><path d="M1340 640 q-50 -60 -70 -40 M1340 640 q10 -80 40 -90 M1340 640 q40 -40 70 -30" stroke="#16201a" stroke-width="14" fill="none" stroke-linecap="round"/>')
    o.append(speaker(960, 700, 180, 200, lit))
    if note:
        o.append('<g transform="rotate(-4 960 730)"><rect x="880" y="704" width="160" height="34" fill="#d9cfae"/></g>')
    o.append(glow(1440, 350, 260, "#4a5a9a", 0.18))
    return "".join(o)


def bedroom(blue_door=0.0, sit=False, man=False, clock="3:00"):
    o = [f'<rect width="{W}" height="{H}" fill="url(#bwall)"/>',
         '<polygon points="0,1080 0,780 1920,780 1920,1080" fill="#0c0c14"/>']
    # doorway left of center, open, hallway beyond
    o.append('<rect x="560" y="260" width="260" height="520" fill="url(#hallg)"/>')
    if blue_door:
        o.append(f'<rect x="560" y="260" width="260" height="520" fill="{BLUE}" opacity="{0.18*blue_door}"/>')
        o.append(f'<polygon points="560,780 820,780 1000,1080 380,1080" fill="{BLUE}" opacity="{0.08*blue_door}"/>')
        o.append(glow(690, 520, 200, BLUE, 0.25 * blue_door))
    o.append('<rect x="560" y="260" width="260" height="520" fill="none" stroke="#05050a" stroke-width="16"/>')
    o.append('<polygon points="820,260 900,240 900,800 820,780" fill="#08080e"/>')
    # window right with moonlight
    o.append('<rect x="1380" y="250" width="300" height="320" fill="#1a2140"/><rect x="1380" y="250" width="300" height="320" fill="none" stroke="#05050a" stroke-width="14"/><line x1="1530" y1="250" x2="1530" y2="570" stroke="#05050a" stroke-width="8"/>')
    o.append(glow(1530, 400, 200, "#6c7cc4", 0.15))
    # bed
    o.append('<rect x="980" y="620" width="40" height="300" fill="#07070c"/>')  # headboard post
    o.append('<path d="M980 640 h40 v-40 h-40z" fill="#07070c"/><rect x="980" y="560" width="660" height="70" rx="20" fill="#07070c"/>'[:0])
    o.append('<rect x="960" y="560" width="40" height="360" fill="#07070b"/><rect x="960" y="740" width="820" height="140" rx="16" fill="#1b1d2c"/><rect x="960" y="860" width="820" height="40" fill="#0b0b12"/>')
    o.append('<path d="M1010 760 q40 -40 140 -30 q30 10 10 40 z" fill="#2a2d40"/>')  # pillow
    if sit:
        # sitting figure under blanket, facing left toward door
        o.append('<path d="M1060 770 C1050 620 1080 560 1140 545 C1210 535 1240 620 1245 770 Z" fill="#05050a"/><circle cx="1140" cy="490" r="52" fill="#05050a"/><path d="M1110 470 q-30 20 -14 70" stroke="#05050a" stroke-width="30" fill="none"/><path d="M1080 600 q-30 60 10 110" stroke="#05050a" stroke-width="26" fill="none" stroke-linecap="round"/>')
        o.append(f'<path d="M1088 480 q-6 10 0 22" stroke="{BLUE}" stroke-width="4" fill="none" opacity="{0.6*blue_door}"/>')
        o.append('<path d="M1060 770 C1300 720 1600 740 1780 760 L1780 860 L960 860 Z" fill="#23263a"/>')
    else:
        o.append('<path d="M1080 770 C1300 720 1600 740 1780 760 L1780 860 L960 860 Z" fill="#23263a"/><ellipse cx="1080" cy="745" rx="45" ry="30" fill="#07070c"/>')
    # nightstand + clock
    o.append('<rect x="780" y="790" width="160" height="160" fill="#0e0e16"/><rect x="800" y="740" width="120" height="52" rx="6" fill="#050508"/>')
    o.append(f'<text x="860" y="780" text-anchor="middle" font-family="{MONO}" font-size="38" fill="#ff3b2f">{clock}</text>')
    o.append(glow(860, 765, 70, "#ff3b2f", 0.35))
    if man:
        o.append(figure(1330, 800, 640, "#020203"))
        o.append(f'')
    o.append(fog(950, "#5a6390", 0.08))
    return "".join(o)


def door(locked):
    o = [f'<rect width="{W}" height="{H}" fill="#0b0b12"/>',
         '<rect x="560" y="0" width="800" height="1080" fill="#1a1b26"/>',
         '<rect x="620" y="60" width="680" height="1020" fill="#23242f"/>',
         '<rect x="680" y="120" width="560" height="360" fill="none" stroke="#14151d" stroke-width="10"/>',
         '<rect x="680" y="560" width="560" height="460" fill="none" stroke="#14151d" stroke-width="10"/>',
         '<rect x="1170" y="400" width="110" height="200" rx="18" fill="#6d6552"/>',
         '<rect x="1180" y="410" width="90" height="180" rx="14" fill="#8a8068"/>',
         '<circle cx="1225" cy="470" r="34" fill="#5a5342"/>']
    ang = 90 if locked else 0
    o.append(f'<g transform="rotate({ang} 1225 470)"><rect x="1213" y="425" width="24" height="90" rx="10" fill="#b8ab88"/></g>')
    o.append('<circle cx="1225" cy="640" r="48" fill="#7a7058"/><circle cx="1225" cy="640" r="30" fill="#9a8e70"/>')
    o.append(glow(1225, 470, 120, BLUE, 0.22))
    if locked:
        o.append(glow(1225, 470, 60, "#ff3b2f", 0.18))
    o.append('<polygon points="0,1080 560,960 1360,960 1920,1080" fill="#07070b" opacity="0.6"/>')
    return "".join(o)


def closeup(spin=False, wave=False):
    o = [f'<rect width="{W}" height="{H}" fill="#06070c"/>',
         '<rect x="0" y="760" width="1920" height="320" fill="#16171f"/><rect x="0" y="750" width="1920" height="16" fill="#2a2c38"/>']
    o.append(speaker(960, 780, 480, 520, 1.0, spin))
    if wave:
        pts = []
        for i in range(60):
            x = 560 + i * 13.5
            a = (30 + 90 * abs(__import__("math").sin(i * 0.55)) * (1 - abs(i - 30) / 34))
            pts.append(f'<rect x="{x:.0f}" y="{190 - a/2:.0f}" width="7" height="{a:.0f}" rx="3" fill="{BLUE}" opacity="0.85"/>')
        o.append("".join(pts) + glow(960, 190, 260, BLUE, 0.2))
    return "".join(o)


save("s1", svg(kitchen(0.0), DEFS))
NOTE = (f'<rect width="{W}" height="{H}" fill="#07080d"/><rect x="0" y="760" width="1920" height="320" fill="#1b1c25"/><rect x="0" y="750" width="1920" height="16" fill="#2c2e3a"/>'
        + glow(1300, 300, 300, "#4a5a9a", 0.15) + speaker(860, 780, 420, 460, 0.0)
        + '<g transform="rotate(-6 1180 900)"><rect x="960" y="830" width="480" height="160" fill="#d9cfae"/>'
        + '<rect x="1150" y="815" width="100" height="34" fill="#cfd6d9" opacity="0.6"/>'
        + f'<text x="1200" y="895" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="30" fill="#2a2218">IF IT TALKS ON ITS OWN</text>'
        + f'<text x="1200" y="950" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="30" fill="#8c1c1c">DON\'T ASK IT ANYTHING</text></g>'
        + glow(1200, 900, 220, "#ffb54a", 0.10))
save("s2", svg(f'<rect width="{W}" height="{H}" fill="#1b1c25"/><g transform="translate(0 -250)">' + NOTE + '</g>', DEFS))
save("s3", svg(bedroom(blue_door=0.6), DEFS))
save("s4", svg(closeup(spin=False), DEFS))
save("s5", svg(door(True), DEFS))
save("s6", svg(bedroom(blue_door=1.0, sit=True, clock="3:04"), DEFS))
save("s7", svg(closeup(spin=True, wave=True), DEFS))
save("s8", svg(bedroom(blue_door=1.0, sit=True, man=True, clock="3:05"), DEFS))
