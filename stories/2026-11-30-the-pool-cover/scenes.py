"""Scenes for The Pool Cover."""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *

# pool perspective: back edge y=600 (x 700..1220), front edge y=1000 (x 360..1560)
def P(t, u):
    xl = 700 - 340 * t; xr = 1220 + 340 * t
    return xl + (xr - xl) * u, 600 + 400 * t


def poly(pts):
    return " ".join(f"{x:.0f},{y:.0f}" for x, y in pts)


def pool_room(mode="night", cover=0.0, door=False, extra_front="", hands=()):
    """Indoor hotel pool seen from the shallow end. cover = fraction of pool covered (from back)."""
    pal = {
        "night": dict(wall="#16222e", side="#101a24", floor="#1c2a33", ceil="#070b12", water1="#1d7f95", water2="#0b3b52", roofsky="#0d1530", light=0.9),
        "dark": dict(wall="#0b1016", side="#080c12", floor="#0e151b", ceil="#04060a", water1="#0f4a5c", water2="#06222f", roofsky="#090d1f", light=0.45),
        "dawn": dict(wall="#3a3a44", side="#2b2c37", floor="#4a4c55", ceil="#16141c", water1="#3fc3cf", water2="#137a8f", roofsky="#e0926a", light=1.0),
    }[mode]
    o = []
    # ceiling with glass roof
    o.append(f'<polygon points="0,0 1920,0 1360,260 560,260" fill="{pal["roofsky"]}"/>')
    if mode == "dawn":
        o.append('<polygon points="0,0 1920,0 1360,260 560,260" fill="url(#dawnsky)"/>')
    else:
        o.append(f'<g>{stars(40, 200, 0.6)}</g>')
    o.append("".join(f'<line x1="{x}" y1="0" x2="{560 + (x) * 800 / 1920:.0f}" y2="260" stroke="#05070b" stroke-width="10"/>' for x in range(0, 1921, 240)))
    o.append('<line x1="300" y1="122" x2="1620" y2="122" stroke="#05070b" stroke-width="8"/>')
    # side walls
    o.append(f'<polygon points="0,0 560,260 560,560 0,1080" fill="{pal["side"]}"/>')
    o.append(f'<polygon points="1920,0 1360,260 1360,560 1920,1080" fill="{pal["side"]}"/>')
    # side windows
    winc = "#f1a77a" if mode == "dawn" else "#0d1733"
    for x0, x1 in ((80, 220), (300, 420), (470, 540)):
        yt0 = 260 * x0 / 560 + 60; yt1 = 260 * x1 / 560 + 60
        yb0 = 1080 - 520 * x0 / 560 - 260; yb1 = 1080 - 520 * x1 / 560 - 260
        o.append(f'<polygon points="{x0},{yt0:.0f} {x1},{yt1:.0f} {x1},{yb1:.0f} {x0},{yb0:.0f}" fill="{winc}" stroke="#05070b" stroke-width="8"/>')
        X0, X1 = 1920 - x0, 1920 - x1
        o.append(f'<polygon points="{X0},{yt0:.0f} {X1},{yt1:.0f} {X1},{yb1:.0f} {X0},{yb0:.0f}" fill="{winc}" stroke="#05070b" stroke-width="8"/>')
    # back wall
    o.append(f'<rect x="560" y="260" width="800" height="300" fill="{pal["wall"]}"/>')
    o.append(f'<rect x="560" y="500" width="800" height="60" fill="#000" opacity="0.25"/>')
    # tile grid on back wall
    o.append("".join(f'<line x1="560" y1="{y}" x2="1360" y2="{y}" stroke="#000" stroke-width="1.5" opacity="0.25"/>' for y in range(290, 560, 30)))
    # door on back wall
    if door:
        o.append('<rect x="1150" y="360" width="110" height="200" fill="#ffc77a"/>')
        o.append('<rect x="1150" y="360" width="110" height="200" fill="#ffc77a" filter="url(#blur30)" opacity="0.9"/>')
        o.append('<polygon points="1150,560 1260,560 1420,800 1000,800" fill="#ffc77a" opacity="0.13"/>')
    else:
        o.append('<rect x="1150" y="360" width="110" height="200" fill="#0a0d12" stroke="#1c252f" stroke-width="5"/>')
    # exit sign
    o.append('<rect x="1165" y="322" width="80" height="28" rx="3" fill="#2a0606"/>')
    o.append(f'<text x="1205" y="344" text-anchor="middle" font-family="{SANS}" font-size="22" font-weight="bold" fill="#ff3b2f">EXIT</text>')
    o.append(glow(1205, 336, 50, "#ff3b2f", 0.35))
    # clock
    o.append('<circle cx="740" cy="350" r="34" fill="#d8d6cc" opacity="0.85"/><circle cx="740" cy="350" r="34" fill="none" stroke="#11161c" stroke-width="5"/>')
    o.append('<line x1="740" y1="350" x2="740" y2="326" stroke="#11161c" stroke-width="4"/><line x1="740" y1="350" x2="722" y2="350" stroke="#11161c" stroke-width="4"/>')
    # deck floor
    o.append(f'<polygon points="0,1080 560,560 1360,560 1920,1080" fill="{pal["floor"]}"/>')
    o.append("".join(f'<line x1="960" y1="420" x2="{x}" y2="1080" stroke="#000" stroke-width="2" opacity="0.18" clip-path="url(#deck)"/>' for x in range(-900, 2900, 140)))
    o.append("".join(f'<line x1="0" y1="{y}" x2="1920" y2="{y}" stroke="#000" stroke-width="2" opacity="0.15" clip-path="url(#deck)"/>' for y in (580, 610, 650, 700, 770, 860, 980)))
    # pool coping
    o.append(f'<polygon points="{poly([(P(0,0)[0]-14,588),(P(0,1)[0]+14,588),(1580,1014),(340,1014)])}" fill="#c8cfd4" opacity="{0.35 if mode != "dawn" else 0.7}"/>')
    # water
    o.append(f'<polygon points="{poly([P(0,0),P(0,1),P(1,1),P(1,0)])}" fill="url(#water)"/>')
    for u in (0.2, 0.4, 0.6, 0.8):
        a, b = P(0, u), P(1, u)
        o.append(f'<line x1="{a[0]:.0f}" y1="{a[1]+6:.0f}" x2="{b[0]:.0f}" y2="{b[1]-6:.0f}" stroke="#06202c" stroke-width="{8}" opacity="0.5"/>')
    # caustic shimmer
    o.append("".join(f'<path d="M{rnd.randint(420,1500)} {rnd.randint(620,990)} q20 -8 40 0 t40 0" stroke="#bff3ff" stroke-width="2.5" fill="none" opacity="{0.25*pal["light"]:.2f}"/>' for _ in range(60)))
    # underwater lights glow
    for u in (0.25, 0.75):
        x, y = P(0.6, u)
        o.append(glow(x, y, 70, "#7ff0ff", 0.25 * pal["light"]))
    # cover
    if cover > 0:
        pts = [P(0, 0), P(0, 1), P(cover, 1), P(cover, 0)]
        o.append(f'<polygon points="{poly(pts)}" fill="url(#coverg)"/>')
        n = 12
        for i in range(1, n):
            t = cover * i / n
            a, b = P(t, -0.01), P(t, 1.01)
            o.append(f'<line x1="{a[0]:.0f}" y1="{a[1]:.0f}" x2="{b[0]:.0f}" y2="{b[1]:.0f}" stroke="#5f9fd8" stroke-width="{1.5 + 3 * t:.1f}" opacity="0.35"/>')
        # bubble dimples
        o.append("".join(f'<circle cx="{P(tt,uu)[0]:.0f}" cy="{P(tt,uu)[1]:.0f}" r="{2+4*tt:.1f}" fill="#7db6ea" opacity="0.18"/>' for tt, uu in [(rnd.uniform(0.02, cover), rnd.uniform(0.02, 0.98)) for _ in range(140)]))
        if cover < 1:
            a, b = P(cover, -0.02), P(cover, 1.02)
            o.append(f'<line x1="{a[0]:.0f}" y1="{a[1]:.0f}" x2="{b[0]:.0f}" y2="{b[1]:.0f}" stroke="#9cc8f0" stroke-width="6"/>')
        for (t, u, s) in hands:
            x, y = P(t, u)
            o.append(hand(x, y, s, op=0.85))
    # reel at the deep (back) end
    if mode == "dawn" or cover > 0:
        rl = "#7a8590" if mode == "dawn" else "#2a333c"
        o.append(f'<rect x="660" y="540" width="600" height="38" rx="19" fill="{"#2a6fb5" if mode == "dawn" else "#173a63"}"/>')
        o.append(f'<rect x="660" y="540" width="600" height="10" rx="5" fill="#fff" opacity="0.15"/>')
        o.append(f'<g fill="{rl}"><rect x="640" y="530" width="20" height="70"/><rect x="1260" y="530" width="20" height="70"/><circle cx="650" cy="559" r="22"/><circle cx="1270" cy="559" r="22"/></g>')
    # ladder (front right)
    lx, ly = P(0.75, 1.0)
    o.append(f'<g stroke="#b9c2c9" stroke-width="9" fill="none" stroke-linecap="round" opacity="{0.6 if mode != "dawn" else 0.9}">'
             f'<path d="M{lx-60:.0f} {ly+40:.0f} v-90 q0 -40 40 -40 q30 0 30 30 v40"/><path d="M{lx+30:.0f} {ly+40:.0f} v-90 q0 -40 40 -40 q30 0 30 30 v40"/></g>')
    o.append(extra_front)
    o.append(fog(700, "#9fe3ff" if mode != "dawn" else "#ffd6b0", 0.08 if mode != "dawn" else 0.12, 120))
    if mode == "dark":
        o.append(f'<rect width="{W}" height="{H}" fill="#000" opacity="0.35"/>')
    defs = (f'<linearGradient id="water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{pal["water2"]}"/><stop offset="1" stop-color="{pal["water1"]}"/></linearGradient>'
            '<linearGradient id="coverg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d2f55"/><stop offset="1" stop-color="#1f5a99"/></linearGradient>'
            '<linearGradient id="dawnsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6f7fb0"/><stop offset="1" stop-color="#f2a678"/></linearGradient>'
            '<clipPath id="deck"><polygon points="0,1080 560,560 1360,560 1920,1080"/></clipPath>' + HANDDEF)
    return "".join(o), defs


HANDDEF = ('<radialGradient id="handg" cx="0.5" cy="0.4" r="0.6"><stop offset="0" stop-color="#9fd0ff"/>'
           '<stop offset="1" stop-color="#3b7fc4"/></radialGradient><filter id="soft"><feGaussianBlur stdDeviation="5"/></filter>')


def hand(cx, cy, s=1.0, op=1.0, rot=0, tint="url(#handg)"):
    """A hand pressed up from underneath plastic: raised palm + spread fingers, soft edged, with tension wrinkles."""
    fingers = [(-78, -120, -28, 26, 92), (-34, -158, -10, 24, 108), (12, -166, 6, 24, 112), (56, -146, 20, 22, 98), (100, -40, 58, 24, 80)]
    g = [f'<g transform="translate({cx:.0f} {cy:.0f}) rotate({rot}) scale({s})" opacity="{op}">']
    # tension wrinkles radiating out
    for ang, ln in ((-150, 150), (-110, 190), (-75, 210), (-40, 190), (-5, 160), (30, 150), (150, 130), (100, 160), (200, 120)):
        import math
        a = math.radians(ang)
        x0, y0 = math.cos(a) * 110, math.sin(a) * 110
        x1, y1 = math.cos(a) * (110 + ln), math.sin(a) * (110 + ln)
        g.append(f'<path d="M{x0:.0f} {y0:.0f} L{x1:.0f} {y1:.0f}" stroke="#a8d4ff" stroke-width="5" opacity="0.16" stroke-linecap="round"/>')
        g.append(f'<path d="M{x0+8:.0f} {y0+8:.0f} L{x1+8:.0f} {y1+8:.0f}" stroke="#04101f" stroke-width="6" opacity="0.22" stroke-linecap="round"/>')
    g.append('<g filter="url(#soft)">')
    g.append('<ellipse cx="10" cy="40" rx="96" ry="112" fill="#04101f" opacity="0.5" transform="translate(14 14)"/>')
    for (x, y, r, w, h) in fingers:
        g.append(f'<rect x="{x - w/2 + 14}" y="{y + 14}" width="{w*2}" height="{h}" rx="{w}" fill="#04101f" opacity="0.5" transform="rotate({r} {x} {y + h})"/>')
    g.append(f'<ellipse cx="10" cy="40" rx="96" ry="112" fill="{tint}"/>')
    for (x, y, r, w, h) in fingers:
        g.append(f'<rect x="{x - w/2}" y="{y}" width="{w*2}" height="{h + 30}" rx="{w}" fill="{tint}" transform="rotate({r} {x} {y + h})"/>')
    g.append('</g>')
    g.append('<ellipse cx="-10" cy="10" rx="50" ry="60" fill="#e8f4ff" opacity="0.25" filter="url(#soft)"/>')
    g.append('</g>')
    return "".join(g)


# S1 — hotel at night with the glowing pool wing
win = "".join(lit_window(x, y, 34, 40, "#ffb54a" if rnd.random() < 0.22 else "#171a26") for x in range(300, 900, 70) for y in range(330, 700, 80))
body, d = pool_room()  # just to get defs
s1 = f'''
<rect width="{W}" height="{H}" fill="url(#sk1)"/>
{stars(140, 420)}
<circle cx="1500" cy="190" r="150" fill="#f1e9d3" opacity="0.12" filter="url(#wb)"/><circle cx="1500" cy="190" r="70" fill="#f1e9d3"/><g fill="#000" opacity="0.07"><circle cx="1481" cy="174" r="17"/><circle cx="1519" cy="209" r="11"/></g>
<rect x="260" y="280" width="660" height="560" fill="#0a0b13"/>
<rect x="260" y="270" width="660" height="18" fill="#05060a"/>
{win}
<g>
<polygon points="900,840 900,560 1500,560 1500,840" fill="#0b2c38"/>
<polygon points="880,566 1200,470 1520,566" fill="#0f3a4a" stroke="#05070b" stroke-width="10"/>
{''.join(f'<line x1="{x}" y1="560" x2="{x}" y2="840" stroke="#05070b" stroke-width="10"/>' for x in range(900, 1501, 100))}
<line x1="900" y1="700" x2="1500" y2="700" stroke="#05070b" stroke-width="8"/>
<rect x="905" y="760" width="590" height="76" fill="#36d0e6" opacity="0.55"/>
{glow(1200, 760, 260, "#36d0e6", 0.45)}
<path d="M920 800 q40 -10 80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0" stroke="#c9f8ff" stroke-width="3" fill="none" opacity="0.6"/>
</g>
<rect x="1040" y="610" width="320" height="50" rx="6" fill="#0c1218" stroke="#36d0e6" stroke-width="3"/>
<text x="1200" y="645" text-anchor="middle" font-family="{SANS}" font-size="28" font-weight="bold" fill="#bff4ff" letter-spacing="4">POOL · CLOSES 10</text>
<path d="M0 840 L1920 840 L1920 1080 L0 1080Z" fill="#0c0f18"/>
<g stroke="#2a2f3c" stroke-width="4">{''.join(f'<line x1="{x}" y1="930" x2="{x+60}" y2="930"/>' for x in range(0, 1920, 140))}</g>
<g fill="#05060a"><rect x="1600" y="560" width="12" height="290"/><rect x="1560" y="556" width="90" height="12"/></g>
<circle cx="1600" cy="575" r="80" fill="#ffcf8a" opacity="0.45" filter="url(#wb)"/>
{fog(860, "#7fd8e8", 0.12)}
'''
save("s1", svg(s1, sky("sk1", "#04060e", "#141a34", "#1f2a44") + d + '<filter id="wb" x="-1" y="-1" width="3" height="3"><feGaussianBlur stdDeviation="35"/></filter>'))

# S2 — the pool room, cover half rolled out, ten o'clock
b, d = pool_room("night", cover=0.45)
save("s2", svg(b, d))

# S3 — cover nearly across; ripples rising under it
rip = "".join(f'<ellipse cx="{P(0.62,0.5)[0]:.0f}" cy="{P(0.62,0.5)[1]:.0f}" rx="{r}" ry="{r*0.32:.0f}" fill="none" stroke="#a8d4ff" stroke-width="4" opacity="{0.6 - r/500:.2f}"/>' for r in (30, 70, 120, 180, 250))
b, d = pool_room("night", cover=0.8, extra_front=rip + glow(P(0.62,0.5)[0], P(0.62,0.5)[1], 60, "#bfe2ff", 0.35))
save("s3", svg(b, d))

# S4 — close-up: a hand pressed up under the blue plastic
ribs = "".join(f'<path d="M0 {y} C480 {y-20} 1440 {y+20} 1920 {y}" stroke="#4d8fd0" stroke-width="3" opacity="0.25" fill="none"/>' for y in range(40, 1080, 70))
dimp = "".join(f'<circle cx="{rnd.randint(0,W)}" cy="{rnd.randint(0,H)}" r="{rnd.choice([6,8,10])}" fill="#6aa8e6" opacity="0.13"/>' for _ in range(500))
s4 = f'''
<rect width="{W}" height="{H}" fill="url(#cv4)"/>
{dimp}{ribs}
{glow(960, 560, 360, "#7fd8ff", 0.25)}
{hand(960, 600, 2.0, rot=-8)}
{glow(1205, 120, 120, "#ff3b2f", 0.18)}
'''
save("s4", svg(s4, '<radialGradient id="cv4" cx="0.5" cy="0.55" r="0.7"><stop offset="0" stop-color="#1f5a99"/><stop offset="1" stop-color="#061629"/></radialGradient>' + HANDDEF))

# S5 — me sitting on the cold tile through the night, the knock still there
me = '''<g fill="#020305">
<ellipse cx="0" cy="-250" rx="40" ry="46"/>
<path d="M-70 -200 C-90 -120 -100 -60 -90 0 L90 0 C100 -60 90 -120 70 -200 C40 -218 -40 -218 -70 -200Z"/>
<path d="M-110 0 C-120 -60 -60 -110 0 -100 C60 -110 120 -60 110 0Z"/>
</g>'''
b, d = pool_room("dark", cover=1.0, hands=((0.55, 0.42, 0.45),),
                 extra_front=f'<g transform="translate(560 1030) scale(1.05)">{me}</g>' + glow(P(0.55,0.42)[0], P(0.55,0.42)[1], 90, "#7fd8ff", 0.3))
save("s5", svg(b, d))

# S6 — morning: cover rolled away, clear empty water
b, d = pool_room("dawn", cover=0.0)
save("s6", svg(b + glow(960, 140, 320, "#ffc48a", 0.35), d))

# S7 — the manager in the lit doorway
mgr = '''<g fill="#030405">
<ellipse cx="1205" cy="418" rx="16" ry="19"/>
<path d="M1180 440 C1176 470 1172 510 1176 560 L1234 560 C1238 510 1234 470 1230 440 C1220 432 1190 432 1180 440Z"/>
</g>'''
b, d = pool_room("dawn", cover=0.0, door=True, extra_front=mgr)
# put manager in door: draw after the door — pool_room draws door then extra_front at end, fine
save("s7", svg(b + '<rect width="1920" height="1080" fill="#000" opacity="0.38"/>', d))

# S8 — tonight: two hands under the cover, red tint
s8 = f'''
<rect width="{W}" height="{H}" fill="url(#cv8)"/>
{dimp}{ribs}
{glow(760, 600, 260, "#7fd8ff", 0.18)}{glow(1180, 520, 260, "#7fd8ff", 0.18)}
{hand(780, 640, 1.45, rot=-14)}
{hand(1160, 540, 1.45, rot=12)}
<rect width="{W}" height="{H}" fill="#5a0008" opacity="0.28"/>
{glow(960, 60, 300, "#ff2a1f", 0.3)}
'''
save("s8", svg(s8, '<radialGradient id="cv8" cx="0.5" cy="0.55" r="0.7"><stop offset="0" stop-color="#173f6e"/><stop offset="1" stop-color="#03080f"/></radialGradient>' + HANDDEF))
