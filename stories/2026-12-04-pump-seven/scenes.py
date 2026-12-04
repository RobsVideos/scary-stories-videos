"""Pump Seven — scenes. Run inside this folder: python3 scenes.py"""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *

R = rnd

def snow(n, y0=0, y1=1080, x0=0, x1=W, op=0.8):
    return "".join(f'<circle cx="{R.randint(x0, x1)}" cy="{R.randint(y0, y1)}" r="{R.choice([1.5, 2, 2.5, 3, 4])}" '
                   f'fill="#e8eef8" opacity="{R.uniform(0.25, op):.2f}"/>' for _ in range(n))

def pump(x, base, lit=True):
    screen = "#9fe6c8" if lit else "#1c2a26"
    return (f'<g><rect x="{x - 34}" y="{base - 190}" width="68" height="190" rx="6" fill="#1a1c26"/>'
            f'<rect x="{x - 34}" y="{base - 190}" width="68" height="34" rx="6" fill="#3b2328"/>'
            f'<rect x="{x - 22}" y="{base - 140}" width="44" height="30" fill="{screen}" opacity="0.8"/>'
            f'<path d="M{x + 34} {base - 120} q30 10 24 70" stroke="#0a0b10" stroke-width="7" fill="none"/>'
            f'<rect x="{x - 50}" y="{base - 6}" width="100" height="14" fill="#2b2e3a"/></g>')

def car(cx, base, lights=True, door_open=False, color="#07080c"):
    body = (f'<path d="M{cx - 260} {base - 40} L{cx - 250} {base - 110} C{cx - 200} {base - 120} {cx - 160} {base - 125} {cx - 130} {base - 128} '
            f'L{cx - 70} {base - 190} L{cx + 120} {base - 190} L{cx + 190} {base - 128} C{cx + 230} {base - 124} {cx + 260} {base - 110} {cx + 265} {base - 40} Z" fill="{color}"/>'
            f'<circle cx="{cx - 160}" cy="{base - 34}" r="40" fill="#020203"/><circle cx="{cx + 170}" cy="{base - 34}" r="40" fill="#020203"/>'
            f'<path d="M{cx - 55} {base - 178} L{cx + 25} {base - 178} L{cx + 25} {base - 132} L{cx - 95} {base - 132} Z" fill="#1d2230"/>'
            f'<path d="M{cx + 40} {base - 178} L{cx + 112} {base - 178} L{cx + 160} {base - 132} L{cx + 40} {base - 132} Z" fill="#1d2230"/>')
    door = ""
    if door_open:
        door = (f'<path d="M{cx + 25} {base - 132} L{cx + 25} {base - 178} L{cx + 40} {base - 178} L{cx + 40} {base - 50} L{cx + 25} {base - 50} Z" fill="#000"/>'
                f'<path d="M{cx - 98} {base - 132} L{cx + 25} {base - 132} L{cx + 25} {base - 50} L{cx - 98} {base - 50} Z" fill="#c9d6c0" opacity="0.25"/>'
                f'<path d="M{cx - 98} {base - 132} L{cx - 175} {base - 150} L{cx - 175} {base - 40} L{cx - 98} {base - 50} Z" fill="{color}" stroke="#2a3040" stroke-width="3"/>')
    hl = ""
    if lights:
        hl = (f'<ellipse cx="{cx - 248}" cy="{base - 88}" rx="16" ry="12" fill="#fff6d8"/>'
              f'<polygon points="{cx - 250},{base - 100} {cx - 900},{base - 230} {cx - 900},{base + 80} {cx - 250},{base - 74}" fill="#fff6d8" opacity="0.22" filter="url(#blur30)"/>'
              f'<circle cx="{cx - 248}" cy="{base - 88}" r="40" fill="#fff6d8" opacity="0.7" filter="url(#blur30)"/>'
              f'<rect x="{cx + 248}" y="{base - 100}" width="16" height="22" fill="#d2242a"/>'
              f'<circle cx="{cx + 256}" cy="{base - 90}" r="26" fill="#d2242a" opacity="0.6" filter="url(#blur30)"/>')
    return body + door + hl

# S1 — gas station under the canopy, snowing
pumps = "".join(pump(x, 820) for x in (620, 720, 820, 920, 1020, 1120))
s1 = f'''
<rect width="{W}" height="{H}" fill="url(#sk1)"/>
{stars(40, 300, 0.4)}
<path d="M0 700 C500 680 1400 690 1920 700 L1920 1080 L0 1080Z" fill="#1c2030"/>
<g transform="translate(1430 260) scale(0.8)"><rect x="-8" y="0" width="16" height="420" fill="#0a0b12"/>
<rect x="-90" y="-150" width="180" height="160" rx="8" fill="#14161e"/><rect x="-78" y="-138" width="156" height="60" fill="#a8242a"/>
<text x="0" y="-96" text-anchor="middle" font-family="{SANS}" font-weight="bold" font-size="40" fill="#f4e7d0">GAS</text>
<text x="0" y="-28" text-anchor="middle" font-family="{MONO}" font-size="44" fill="#ffb54a">3.19</text></g>
<g fill="#0a0b12"><rect x="1210" y="460" width="300" height="300"/><rect x="1195" y="440" width="330" height="30"/></g>
<rect x="1240" y="540" width="110" height="150" fill="#f2d08a" opacity="0.9"/><rect x="1370" y="540" width="110" height="150" fill="#f2d08a" opacity="0.9"/>
<rect x="1240" y="540" width="240" height="150" fill="#f2d08a" opacity="0.5" filter="url(#blur30)"/>
<rect x="1252" y="610" width="30" height="80" fill="#0a0b12"/>
<rect x="540" y="380" width="660" height="56" fill="#d6dbe8"/>
<rect x="540" y="426" width="660" height="14" fill="#a8242a"/>
<rect x="540" y="440" width="660" height="10" fill="#fff4da" opacity="0.9"/>
<polygon points="560,450 1180,450 1320,840 420,840" fill="#fff4da" opacity="0.14" filter="url(#blur30)"/>
<rect x="580" y="450" width="16" height="380" fill="#2b2e3a"/><rect x="1150" y="450" width="16" height="380" fill="#2b2e3a"/>
<rect x="520" y="800" width="700" height="40" fill="#cfd6e4" opacity="0.18"/>
<rect x="1080" y="560" width="70" height="70" fill="#1a1c26" opacity="0"/>
{pumps}
<path d="M0 860 C600 840 1300 850 1920 860 L1920 1080 L0 1080Z" fill="#dfe5ef" opacity="0.22"/>
{fog(760, "#b9c3d8", 0.12)}
{snow(320)}
'''
save("s1", svg(s1, sky("sk1", "#04050c", "#141a2e", "#2b3147")))

# S2 — the gravel patch past the ice chest
s2 = f'''
<rect width="{W}" height="{H}" fill="url(#sk2)"/>
<path d="M0 640 C600 620 1300 630 1920 640 L1920 1080 L0 1080Z" fill="#141826"/>
{dead_tree(1500, 650, 300)}
<g transform="translate(560 520)">
<rect x="0" y="0" width="300" height="230" rx="8" fill="#c9d0dc"/>
<rect x="0" y="0" width="300" height="230" rx="8" fill="#000" opacity="0.35"/>
<rect x="20" y="30" width="260" height="70" fill="#1d4f8c"/>
<text x="150" y="86" text-anchor="middle" font-family="{SANS}" font-weight="bold" font-size="58" fill="#e9eef6">ICE</text>
<line x1="150" y1="120" x2="150" y2="230" stroke="#6a7280" stroke-width="4"/>
<rect x="0" y="-12" width="300" height="16" fill="#e8edf5" opacity="0.8"/>
</g>
<rect x="420" y="430" width="1080" height="10" fill="#fff4da" opacity="0.15"/>
<path d="M880 760 C960 720 1240 715 1360 740 C1420 760 1400 830 1300 850 C1150 875 960 870 880 840 C840 820 840 780 880 760Z" fill="#0b0c12"/>
<path d="M880 760 C960 720 1240 715 1360 740 C1420 760 1400 830 1300 850 C1150 875 960 870 880 840 C840 820 840 780 880 760Z" fill="#dfe5ef" opacity="0.18"/>
{''.join(f'<circle cx="{R.randint(900, 1360)}" cy="{R.randint(745, 860)}" r="{R.choice([2, 3])}" fill="#3a3c46"/>' for _ in range(90))}
<path d="M0 900 C600 880 1300 890 1920 900 L1920 1080 L0 1080Z" fill="#dfe5ef" opacity="0.15"/>
{fog(800, "#9aa6c0", 0.15)}
{snow(260)}
'''
save("s2", svg(s2, sky("sk2", "#03040a", "#0f1424", "#202638")))

# S3 — the register screen, pump seven
s3 = f'''
<rect width="{W}" height="{H}" fill="#07070b"/>
<rect x="0" y="760" width="{W}" height="320" fill="#1a1510"/>
<rect x="0" y="750" width="{W}" height="16" fill="#2b2219"/>
<g transform="translate(560 180)">
<rect x="-30" y="-30" width="860" height="560" rx="24" fill="#16171c"/>
<rect x="0" y="0" width="800" height="500" rx="10" fill="#071018"/>
{''.join(f'<rect x="{30 + (i % 4) * 190}" y="{40 + (i // 4) * 140}" width="170" height="110" rx="8" fill="#0f2633" stroke="#2f6b80" stroke-width="3"/>'
         f'<text x="{115 + (i % 4) * 190}" y="{110 + (i // 4) * 140}" text-anchor="middle" font-family="{MONO}" font-size="44" fill="#5fb6cf">{i + 1}</text>' for i in range(6))}
<rect x="410" y="320" width="360" height="150" rx="10" fill="#3a0c10" stroke="#ff3b2f" stroke-width="5"/>
<text x="590" y="390" text-anchor="middle" font-family="{MONO}" font-weight="bold" font-size="66" fill="#ff5a4a">7</text>
<text x="590" y="445" text-anchor="middle" font-family="{MONO}" font-size="34" fill="#ff8a7a">READY</text>
<text x="40" y="470" font-family="{MONO}" font-size="30" fill="#5fb6cf" opacity="0.7">03:00 AM</text>
</g>
<rect x="960" y="480" width="400" height="200" fill="#ff3b2f" opacity="0.25" filter="url(#blur60)"/>
<rect x="530" y="150" width="860" height="560" fill="#5fb6cf" opacity="0.05" filter="url(#blur60)"/>
'''
save("s3", svg(s3))

# S4 — out the window: empty gravel, untouched snow
s4 = f'''
<rect width="{W}" height="{H}" fill="#06060a"/>
<rect x="300" y="140" width="1320" height="700" fill="url(#sk4)"/>
<path d="M300 600 C700 585 1200 590 1620 600 L1620 840 L300 840Z" fill="#c8d0de" opacity="0.35"/>
<rect x="300" y="420" width="1320" height="8" fill="#fff4da" opacity="0.2"/>
<g transform="translate(420 520)"><rect x="0" y="0" width="160" height="120" fill="#8a93a3" opacity="0.6"/><rect x="0" y="-8" width="160" height="10" fill="#e8edf5" opacity="0.6"/></g>
<ellipse cx="1050" cy="690" rx="320" ry="70" fill="#d9e0ec" opacity="0.4"/>
{snow(240, 140, 840, 300, 1620)}
<rect x="300" y="140" width="1320" height="700" fill="#9fb4e8" opacity="0.05"/>
<g fill="#0c0b10"><rect x="0" y="0" width="300" height="{H}"/><rect x="1620" y="0" width="300" height="{H}"/>
<rect x="0" y="0" width="{W}" height="140"/><rect x="0" y="840" width="{W}" height="240"/>
<rect x="950" y="140" width="20" height="700"/></g>
<rect x="0" y="840" width="{W}" height="30" fill="#2b2219"/>
<path d="M330 820 l120 -60 l10 8 l-110 60z" fill="#ffffff" opacity="0.06"/>
<ellipse cx="960" cy="860" rx="600" ry="40" fill="#f2d08a" opacity="0.08" filter="url(#blur30)"/>
'''
save("s4", svg(s4, sky("sk4", "#0a0d18", "#1c2236", "#3a4258")))

# S5 / S5b — security monitor: a car where nothing stands
def cctv(inner, label="CAM 3  PUMPS", tint="#9fc0b0"):
    scan = "".join(f'<line x1="0" y1="{y}" x2="800" y2="{y}" stroke="#000" stroke-width="2" opacity="0.35"/>' for y in range(0, 520, 6))
    return f'''
<rect width="{W}" height="{H}" fill="#050507"/>
<rect x="0" y="800" width="{W}" height="280" fill="#15110d"/>
<g transform="translate(560 170)">
<rect x="-50" y="-50" width="900" height="620" rx="40" fill="#1b1c20"/>
<svg x="0" y="0" width="800" height="520" viewBox="0 0 800 520">
<rect width="800" height="520" fill="#0d1210"/>
{inner}
<rect width="800" height="520" fill="{tint}" opacity="0.08"/>
{scan}
<text x="24" y="44" font-family="{MONO}" font-size="28" fill="#e6efe8">{label}</text>
<text x="776" y="44" text-anchor="end" font-family="{MONO}" font-size="28" fill="#e6efe8">03:04</text>
<circle cx="24" cy="496" r="9" fill="#ff3b2f"/><text x="42" y="505" font-family="{MONO}" font-size="24" fill="#ff8a7a">REC</text>
</svg>
<circle cx="760" cy="590" r="8" fill="#3dff9a"/>
</g>
<rect x="540" y="160" width="840" height="560" fill="#9fc0b0" opacity="0.06" filter="url(#blur60)"/>
'''

lot = f'''<rect width="800" height="300" fill="#1b2220"/>
<path d="M0 300 L800 280 L800 520 L0 520Z" fill="#6f7a78"/>
<rect x="40" y="170" width="140" height="110" fill="#8e9894"/><text x="110" y="220" text-anchor="middle" font-family="{SANS}" font-weight="bold" font-size="34" fill="#2c3a4c">ICE</text>
{snow(120, 0, 520, 0, 800)}'''
car_in = f'<g transform="translate(70 120) scale(0.95)">{car(520, 340)}</g>'
car_door = f'<g transform="translate(70 120) scale(0.95)">{car(520, 340, door_open=True)}</g>'
save("s5", svg(cctv(lot + car_in)))
save("s5b", svg(cctv(lot + car_door)))

# S6 — hands flat on the counter, keypad untouched
def hand(x, y, flip=1):
    return (f'<g transform="translate({x} {y}) scale({flip} 1)" fill="#2a1f1a">'
            f'<ellipse cx="0" cy="0" rx="120" ry="70"/>'
            + "".join(f'<rect x="{dx}" y="{-150 + abs(dx) * 0.4:.0f}" width="34" height="{140 - abs(dx) * 0.3:.0f}" rx="17"/>' for dx in (-80, -38, 4, 46)) +
            f'<rect x="80" y="-40" width="110" height="34" rx="17" transform="rotate(-30 80 -20)"/>'
            f'<rect x="-60" y="30" width="140" height="220" rx="50"/></g>')
s6 = f'''
<rect width="{W}" height="{H}" fill="#060507"/>
<polygon points="0,520 1920,520 1920,1080 0,1080" fill="url(#ctr)"/>
<g transform="translate(860 560)">
<rect x="0" y="0" width="200" height="240" rx="12" fill="#14161c"/>
{''.join(f'<rect x="{18 + (i % 3) * 60}" y="{20 + (i // 3) * 54}" width="46" height="40" rx="6" fill="#2a2e38"/>' for i in range(12))}
<rect x="18" y="20" width="46" height="40" rx="6" fill="#2a2e38"/>
</g>
<rect x="938" y="236" width="44" height="18" fill="#ff3b2f" opacity="0.0"/>
{hand(700, 830)}
{hand(1220, 830, -1)}
<rect x="740" y="170" width="440" height="290" rx="14" fill="#16171c"/>
<rect x="760" y="190" width="400" height="250" rx="10" fill="#071018"/>
<rect x="960" y="320" width="180" height="100" rx="8" fill="#3a0c10" stroke="#ff3b2f" stroke-width="4"/>
<text x="1050" y="388" text-anchor="middle" font-family="{MONO}" font-weight="bold" font-size="54" fill="#ff5a4a">7</text>
<circle cx="1050" cy="370" r="140" fill="#ff3b2f" opacity="0.2" filter="url(#blur60)"/>
<ellipse cx="960" cy="700" rx="700" ry="200" fill="#ff3b2f" opacity="0.06" filter="url(#blur60)"/>
'''
save("s6", svg(s6, '<linearGradient id="ctr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2119"/><stop offset="1" stop-color="#0d0a08"/></linearGradient>'))

# S7 — playback: camera behind the counter, front door open
store = f'''<rect width="800" height="520" fill="#1c201e"/>
<path d="M0 400 L800 400 L800 520 L0 520Z" fill="#2c3230"/>
<rect x="0" y="330" width="800" height="70" fill="#3a3f3c"/>
<rect x="300" y="80" width="200" height="320" fill="#56605c"/>
<rect x="316" y="96" width="168" height="300" fill="#a8b4b0"/>
{''.join(f'<rect x="{x}" y="90" width="120" height="16" fill="#4a524f"/><rect x="{x}" y="140" width="120" height="16" fill="#4a524f"/><rect x="{x}" y="190" width="120" height="16" fill="#4a524f"/>' for x in (40, 160, 600, 660))}
<polygon points="316,96 484,96 520,80 520,400 484,396 316,396" fill="#0d1210" opacity="0.0"/>
<polygon points="484,96 560,70 560,410 484,396" fill="#6a7470"/>
{snow(30, 100, 390, 320, 480)}'''
s7 = cctv(store, "CAM 1  REGISTER")
save("s7", svg(s7))

# S8 — someone standing right behind me
clerk = '<g fill="#0b0d0c"><ellipse cx="300" cy="250" rx="34" ry="42"/><path d="M230 400 L240 310 C250 290 350 290 360 310 L370 400Z"/></g>'
thing = f'<g opacity="0.92">{figure(345, 400, 360, "#000")}</g>' + '<g fill="#ff3b2f"><circle cx="333" cy="81" r="4"/><circle cx="357" cy="81" r="4"/></g><g fill="#ff3b2f" opacity="0.6" filter="url(#blur8)"><circle cx="333" cy="81" r="9"/><circle cx="357" cy="81" r="9"/></g>'
s8 = cctv(store + thing + clerk, "CAM 1  REGISTER", tint="#c06060")
s8 = s8.replace(">03:04<", ">05:51<")
save("s8", svg(s8))
print("ok")
