"""Scenes for The Dumbwaiter."""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *
import math

DEFS = (sky("nsky", "#03050c", "#121a36", "#2e2a4a")
        + '<linearGradient id="wallg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0e0c12"/><stop offset="1" stop-color="#1d1619"/></linearGradient>'
        + '<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a2c18"/><stop offset="1" stop-color="#22140b"/></linearGradient>'
        + '<linearGradient id="woodD" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2c1a0f"/><stop offset="0.5" stop-color="#3d2514"/><stop offset="1" stop-color="#24150c"/></linearGradient>'
        + '<linearGradient id="shaft" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#010102"/><stop offset="1" stop-color="#0b0807"/></linearGradient>'
        + '<linearGradient id="redshaft" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a120c"/><stop offset="1" stop-color="#1a0403"/></linearGradient>'
        + '<radialGradient id="brass" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stop-color="#ffe3a0"/><stop offset="0.45" stop-color="#c49a45"/><stop offset="1" stop-color="#4e3510"/></radialGradient>'
        + '<linearGradient id="counter" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1d16"/><stop offset="1" stop-color="#0c0806"/></linearGradient>'
        + f'<clipPath id="hclip"><rect x="810" y="330" width="300" height="300"/></clipPath>'
        + '<filter id="blur3"><feGaussianBlur stdDeviation="3"/></filter><filter id="blur14"><feGaussianBlur stdDeviation="14"/></filter>')

HX, HY, HW, HH = 810, 330, 300, 300   # hatch opening


def rope(x, y0, y1, w=7, color="#a68a5c", moving=False):
    out = f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{y1}" stroke="{color}" stroke-width="{w}"/>'
    out += "".join(f'<line x1="{x - w/2}" y1="{y}" x2="{x + w/2}" y2="{y + 8}" stroke="#5a4528" stroke-width="2"/>' for y in range(int(y0), int(y1), 14))
    if moving:
        out += "".join(f'<line x1="{x + dx}" y1="{y}" x2="{x + dx}" y2="{y - 60}" stroke="#e8d6b0" stroke-width="2" opacity="0.35"/>' for dx, y in ((-14, 420), (14, 520), (-16, 600), (15, 380), (-13, 700)))
    return out


def box(x, y, w=HW - 40, h=230, lit=None):
    """The dumbwaiter car: open-fronted wooden box with a shelf."""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#woodD)"/>'
            f'<rect x="{x + 14}" y="{y + 14}" width="{w - 28}" height="{h - 28}" fill="#120a06"/>'
            f'<rect x="{x + 14}" y="{y + h/2 - 6}" width="{w - 28}" height="12" fill="#3a2414"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="10" fill="#5a3a1f"/><rect x="{x}" y="{y + h - 10}" width="{w}" height="10" fill="#5a3a1f"/>')


def bell(cx, cy, s=1.0, ringing=False):
    o = (f'<path d="M{cx + 40*s} {cy - 60*s} h{60*s} v{14*s} h{-46*s} v{28*s} h{-14*s}z" fill="#2a1a10"/>'
         f'<circle cx="{cx}" cy="{cy}" r="{70*s}" fill="#ffcf73" opacity="{0.35 if ringing else 0.12}" filter="url(#blur30)"/>'
         f'<path d="M{cx - 34*s} {cy + 26*s} C{cx - 34*s} {cy - 30*s} {cx - 20*s} {cy - 40*s} {cx} {cy - 40*s} C{cx + 20*s} {cy - 40*s} {cx + 34*s} {cy - 30*s} {cx + 34*s} {cy + 26*s} L{cx + 42*s} {cy + 34*s} L{cx - 42*s} {cy + 34*s}z" fill="url(#brass)"/>'
         f'<rect x="{cx - 4*s}" y="{cy - 56*s}" width="{8*s}" height="{18*s}" fill="#8a6a2a"/>'
         f'<circle cx="{cx + (6*s if ringing else 0)}" cy="{cy + 40*s}" r="{8*s}" fill="#6b4c1a"/>'
         f'<line x1="{cx}" y1="{cy - 50*s}" x2="{cx + 46*s}" y2="{cy - 50*s}" stroke="#2a1a10" stroke-width="{6*s}"/>')
    if ringing:
        for k, r in enumerate((60, 90, 120)):
            for sgn in (-1, 1):
                a0, a1 = (-0.7, 0.7) if sgn > 0 else (math.pi - 0.7, math.pi + 0.7)
                x0, y0 = cx + r*s*math.cos(a0), cy + r*s*math.sin(a0)
                x1, y1 = cx + r*s*math.cos(a1), cy + r*s*math.sin(a1)
                o += f'<path d="M{x0:.0f} {y0:.0f} A{r*s:.0f} {r*s:.0f} 0 0 1 {x1:.0f} {y1:.0f}" stroke="#ffe0a0" stroke-width="{5*s:.0f}" fill="none" opacity="{0.7 - k*0.2:.2f}" stroke-linecap="round"/>' if sgn > 0 else \
                     f'<path d="M{x0:.0f} {y0:.0f} A{r*s:.0f} {r*s:.0f} 0 0 1 {x1:.0f} {y1:.0f}" stroke="#ffe0a0" stroke-width="{5*s:.0f}" fill="none" opacity="{0.7 - k*0.2:.2f}" stroke-linecap="round"/>'
    return o


def kitchen(state="box", red=False, person=False, door=False, knock=False):
    """Kitchen wall with the dumbwaiter hatch. state: box | empty | coming"""
    o = [f'<rect width="{W}" height="{H}" fill="url(#wallg)"/>']
    # wallpaper stripes
    o.append('<g opacity="0.25">' + "".join(f'<rect x="{x}" y="0" width="22" height="720" fill="#2a2028"/>' for x in range(0, W, 70)) + '</g>')
    # wainscot
    o.append('<rect x="0" y="720" width="1920" height="360" fill="#140d0a"/>')
    o.append("".join(f'<rect x="{x}" y="760" width="150" height="260" fill="none" stroke="#24170f" stroke-width="6"/>' for x in range(30, W, 190)))
    o.append('<rect x="0" y="712" width="1920" height="16" fill="#2a1a10"/>')
    # window left with moonlight
    o.append('<rect x="250" y="200" width="300" height="380" fill="#0a1022"/>')
    o.append('<rect x="250" y="200" width="300" height="380" fill="#7f9cd8" opacity="0.22"/>')
    o.append('<circle cx="470" cy="290" r="40" fill="#e9ecf6" opacity="0.6"/>')
    o.append('<path d="M250 520 C320 480 360 500 420 470 C470 450 520 470 550 440 L550 580 L250 580Z" fill="#05070e"/>')
    o.append('<g stroke="#120c09" stroke-width="12"><line x1="400" y1="200" x2="400" y2="580"/><line x1="250" y1="390" x2="550" y2="390"/></g>')
    o.append('<rect x="240" y="190" width="320" height="400" fill="none" stroke="#1c120c" stroke-width="18"/>')
    o.append('<polygon points="250,580 550,580 700,1080 300,1080" fill="#9fb4e8" opacity="0.05"/>')
    # hatch frame
    o.append(f'<rect x="{HX - 30}" y="{HY - 30}" width="{HW + 60}" height="{HH + 60}" fill="url(#wood)"/>')
    inner = "url(#redshaft)" if red else "url(#shaft)"
    o.append(f'<rect x="{HX}" y="{HY}" width="{HW}" height="{HH}" fill="{inner}"/>')
    if not door:
        o.append(f'<g stroke="#000" stroke-width="3" opacity="0.6">' + "".join(f'<line x1="{HX}" y1="{y}" x2="{HX + HW}" y2="{y}"/>' for y in range(HY + 30, HY + HH, 40)) + '</g>')
        o.append(rope(HX + HW - 40, HY, HY + HH, moving=(state == "empty")))
        o.append(rope(HX + HW - 22, HY, HY + HH, w=6, color="#8a7048", moving=(state == "empty")))
        if state == "box":
            o.append(box(HX + 20, HY + HH - 230))
        elif state == "coming":
            o.append(f'<g clip-path="url(#hclip)">' + box(HX + 20, HY - 20, h=250) + '</g>')
            o.append(f'<rect x="{HX + 34}" y="{HY + 120}" width="{HW - 68}" height="96" fill="#050101"/>')
            o.append(eyes(HX + 150, HY + 168, gap=40, r=7))
            o.append(f'<path d="M{HX + 60} {HY + 216} q30 -40 60 -10 q30 -40 60 -6 q30 -36 50 -4 L{HX + 230} {HY + 216}z" fill="#0a0303"/>')
            o.append(f'<rect x="{HX}" y="{HY}" width="{HW}" height="{HH}" fill="#ff3020" opacity="0.06"/>')
        else:
            o.append(''.join(f'<circle cx="{HX + 40 + (k*53) % 220}" cy="{HY + 30 + (k*71) % 260}" r="2.5" fill="#d8c8a8" opacity="0.5"/>' for k in range(18)))
        if red:
            o.append(f'<rect x="{HX - 60}" y="{HY - 60}" width="{HW + 120}" height="{HH + 120}" fill="#ff2a1a" opacity="0.25" filter="url(#blur60)"/>')
    else:
        # closed little door with hook latch
        o.append(f'<rect x="{HX}" y="{HY}" width="{HW}" height="{HH}" fill="url(#woodD)"/>')
        o.append(f'<rect x="{HX + 26}" y="{HY + 26}" width="{HW - 52}" height="{HH - 52}" fill="none" stroke="#1a0f08" stroke-width="7"/>')
        o.append(f'<rect x="{HX + HW - 40}" y="{HY + 130}" width="20" height="40" rx="6" fill="url(#brass)"/>')
        o.append(f'<path d="M{HX + HW + 8} {HY + 150} h40" stroke="#b08c3e" stroke-width="6"/><circle cx="{HX + HW + 50}" cy="{HY + 150}" r="8" fill="none" stroke="#b08c3e" stroke-width="5"/>')
        if red:
            seam = '#ff3a22'
            o.append(f'<rect x="{HX - 4}" y="{HY - 4}" width="{HW + 8}" height="{HH + 8}" fill="none" stroke="{seam}" stroke-width="6"/>')
            o.append(f'<rect x="{HX - 4}" y="{HY - 4}" width="{HW + 8}" height="{HH + 8}" fill="none" stroke="{seam}" stroke-width="18" filter="url(#blur8)" opacity="0.8"/>')
            o.append(f'<rect x="{HX - 60}" y="{HY - 60}" width="{HW + 120}" height="{HH + 120}" fill="#ff2a1a" opacity="0.18" filter="url(#blur60)"/>')
        if knock:
            for k, (dx, dy) in enumerate(((-70, 0), (HW + 70, 0), (HW / 2, -70))):
                pass
            o.append(f'<g stroke="#f0d8c0" stroke-width="5" fill="none" opacity="0.6" stroke-linecap="round">'
                     f'<path d="M{HX - 50} {HY + 100} q-20 50 0 100"/><path d="M{HX - 80} {HY + 80} q-28 70 0 140"/>'
                     f'<path d="M{HX + HW + 50} {HY + 100} q20 50 0 100"/><path d="M{HX + HW + 80} {HY + 80} q28 70 0 140"/></g>')
    # bell on bracket above right corner
    o.append(bell(HX + HW + 90, HY - 10, 0.8))
    # counter under hatch
    o.append('<rect x="560" y="690" width="800" height="40" fill="#3a271b"/>')
    o.append('<rect x="580" y="730" width="760" height="350" fill="url(#counter)"/>')
    o.append('<g stroke="#0a0605" stroke-width="5">' + "".join(f'<line x1="{x}" y1="730" x2="{x}" y2="1080"/>' for x in (830, 1090)) + '</g>')
    # hanging pots right
    o.append('<g fill="#0a0708"><rect x="1380" y="260" width="360" height="10"/>'
             '<circle cx="1440" cy="380" r="55"/><rect x="1436" y="270" width="8" height="60"/>'
             '<circle cx="1580" cy="400" r="70"/><rect x="1576" y="270" width="8" height="70"/>'
             '<path d="M1680 300 v40 c0 70 60 70 60 0 v-40z"/></g>')
    o.append('<g fill="#0c0807"><rect x="660" y="640" width="70" height="50"/><path d="M1200 690 c0 -60 70 -60 70 0z"/></g>')
    if not red:
        o.append(glow(700, 620, 60, "#ffb04a", 0.25))
        o.append('<rect x="693" y="600" width="14" height="40" fill="#e8dcc0"/><ellipse cx="700" cy="592" rx="6" ry="12" fill="#ffcf7a"/>')
    if person:
        px, pb = 520, 1080
        o.append(f'<g fill="#030203"><circle cx="{px}" cy="{pb - 520}" r="62"/><rect x="{px - 22}" y="{pb - 470}" width="44" height="50"/>'
                 f'<path d="M{px - 190} {pb} C{px - 190} {pb - 300} {px - 160} {pb - 420} {px} {pb - 430} C{px + 160} {pb - 420} {px + 190} {pb - 300} {px + 190} {pb}z"/></g>')
        o.append(f'<path d="M{px + 40} {pb - 575} q40 30 30 90" stroke="#9fb4e8" stroke-width="6" fill="none" opacity="0.35"/>')
    o.append(fog(1000, "#8a87a8", 0.08))
    return svg("".join(o), DEFS)


# s1 — kitchen with dumbwaiter
save("s1", kitchen("box"))

# s2 — the old Victorian at night, sealed third floor
o = [f'<rect width="{W}" height="{H}" fill="url(#nsky)"/>', stars(140, 520), moon(1500, 220, 90)]
o.append('<path d="M0 820 C400 790 900 800 1300 810 C1600 820 1800 800 1920 810 L1920 1080 L0 1080Z" fill="#0e0c18"/>')
o.append('<g fill="#08070d">'
         '<rect x="700" y="300" width="520" height="540"/>'
         '<polygon points="680,310 960,150 1240,310"/>'
         '<rect x="1160" y="230" width="140" height="610"/><polygon points="1150,240 1230,110 1310,240"/>'
         '<rect x="640" y="680" width="640" height="20"/><g>' + "".join(f'<rect x="{x}" y="700" width="14" height="140"/>' for x in range(660, 1280, 80)) + '</g>'
         '<rect x="1060" y="200" width="36" height="90"/></g>')
# third floor boarded
for wx in (800, 1060):
    o.append(f'<rect x="{wx}" y="340" width="70" height="90" fill="#141220"/>')
    o.append(f'<g fill="#2a2018"><rect x="{wx - 8}" y="355" width="86" height="14" transform="rotate(-12 {wx + 35} 362)"/><rect x="{wx - 8}" y="395" width="86" height="14" transform="rotate(10 {wx + 35} 402)"/></g>')
o.append('<rect x="905" y="360" width="50" height="60" fill="#141220"/><g fill="#2a2018"><rect x="898" y="375" width="64" height="12" transform="rotate(-8 930 381)"/></g>')
# second floor dark
for wx in (780, 920, 1070):
    o.append(f'<rect x="{wx}" y="480" width="70" height="100" fill="#0d0c16"/>')
o.append('<rect x="1200" y="300" width="60" height="80" fill="#0d0c16"/>')
# ground floor kitchen lit
o.append(lit_window(1060, 590, 80, 80))
o.append(lit_window(790, 590, 80, 80, "#3a2a20"))
o.append(dead_tree(400, 830, 380))
o.append(grass(1080, 260, "#06050b", (20, 50)))
o.append(fog(800, "#8a87a8", 0.12))
save("s2", svg("".join(o), DEFS))

# s3 — the brass bell ringing, close up
o = [f'<rect width="{W}" height="{H}" fill="#0b0809"/>',
     '<rect x="0" y="0" width="1920" height="1080" fill="url(#wallg)"/>',
     '<g opacity="0.3">' + "".join(f'<rect x="{x}" y="0" width="40" height="1080" fill="#2a2028"/>' for x in range(0, W, 120)) + '</g>',
     '<rect x="600" y="760" width="720" height="320" fill="url(#wood)"/>',
     '<rect x="600" y="760" width="720" height="20" fill="#5a3a1f"/>',
     '<rect x="640" y="800" width="640" height="300" fill="#020101"/>',
     rope(1180, 0, 1080, w=12), rope(1215, 0, 1080, w=10, color="#8a7048"),
     '<path d="M1180 470 C1100 440 1060 420 1010 400" stroke="#4a3a24" stroke-width="3" fill="none"/>',
     bell(960, 480, 2.6, ringing=True)]
save("s3", svg("".join(o), DEFS))

# s4 — me in the dark kitchen, not touching the rope
save("s4", kitchen("box", person=True))

# s5 — looking up the shaft
o = [f'<rect width="{W}" height="{H}" fill="#020102"/>']
cx, cy = 960, 300
for k in range(10):
    t = k / 10
    w = 900 * (1 - t) + 60 * t; h = 1000 * (1 - t) + 60 * t
    y = cy + (1080 - cy) * (1 - t) - h / 2 * (1 - t)
    o.append(f'<rect x="{cx - w/2:.0f}" y="{cy - h/2 + (1 - t)*300:.0f}" width="{w:.0f}" height="{h:.0f}" fill="none" stroke="#2a1c12" stroke-width="{10*(1-t)+1:.1f}" opacity="{0.9 - t*0.5:.2f}"/>')
o.append(f'<polygon points="510,1080 930,270 990,270 1410,1080" fill="#9fb4e8" opacity="0.03"/>')
o.append('<rect x="930" y="270" width="60" height="60" fill="#c8c0b8" opacity="0.85"/>')
o.append(glow(960, 300, 60, "#e8e0d8", 0.5))
o.append('<rect x="942" y="282" width="36" height="40" fill="#0a0606"/>')
o.append(eyes(960, 296, gap=14, r=2.6, color="#ff4a3a"))
o.append('<line x1="1100" y1="1080" x2="972" y2="300" stroke="#a68a5c" stroke-width="10"/><line x1="1150" y1="1080" x2="980" y2="300" stroke="#8a7048" stroke-width="8"/>')
o.append('<g fill="#d8c8a8" opacity="0.5">' + "".join(f'<circle cx="{rnd.randint(600, 1320)}" cy="{rnd.randint(350, 1050)}" r="{rnd.choice([1.5, 2.5, 3])}"/>' for _ in range(60)) + '</g>')
o.append('<path d="M0 1080 L0 0 L540 0 L540 1080Z" fill="#0d0907" opacity="0.6"/><path d="M1920 1080 L1920 0 L1380 0 L1380 1080Z" fill="#0d0907" opacity="0.6"/>')
save("s5", svg("".join(o), DEFS))

# s6 — the box is gone, rope moving on its own
save("s6", kitchen("empty"))

# s7 — box coming back down, heavier, red
save("s7", kitchen("coming", red=True))

# s8 — three nights later: little door shut
save("s8", kitchen(door=True))
# s8b — it knocks
save("s8b", kitchen(door=True, red=True, knock=True))
print("ok")
