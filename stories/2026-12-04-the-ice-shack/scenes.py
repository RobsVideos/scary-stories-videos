"""Scenes for 'The Ice Shack' — grandpa's ice fishing shack, a rule burned in wood, and what came up the line."""
import sys; sys.path.insert(0, "../../toolkit")
from scenekit import *
import random

r = random.Random(23)


def snow(n, op=0.7, ymax=H):
    return "".join(f'<circle cx="{r.randint(0, W)}" cy="{r.randint(0, ymax)}" r="{r.choice([1.5, 2, 2.6, 3.2])}" '
                   f'fill="#e8eef8" opacity="{r.uniform(0.2, op):.2f}"/>' for _ in range(n))


def pines(y, color, n=30, hmin=60, hmax=150, x0=0, x1=W):
    out = []
    for _ in range(n):
        x = r.randint(x0, x1); h = r.randint(hmin, hmax); w = h * 0.32
        out.append(f'<polygon points="{x},{y - h} {x - w:.0f},{y} {x + w:.0f},{y}" fill="{color}"/>')
    return "".join(out)


def shack(cx, base, s=1.0, win="#ffb54a", lit=True):
    """Small wooden ice-fishing shack with a stovepipe and one warm window."""
    w, h = 300 * s, 230 * s
    x = cx - w / 2
    boards = "".join(f'<line x1="{x + i * w / 8:.0f}" y1="{base - h:.0f}" x2="{x + i * w / 8:.0f}" y2="{base}" stroke="#0e0a08" stroke-width="{3 * s:.1f}"/>' for i in range(1, 8))
    window = lit_window(cx + 40 * s, base - 170 * s, 70 * s, 60 * s, win) if lit else f'<rect x="{cx + 40 * s}" y="{base - 170 * s}" width="{70 * s}" height="{60 * s}" fill="#141820"/>'
    return f'''
<ellipse cx="{cx}" cy="{base + 6 * s}" rx="{w * 0.75:.0f}" ry="{22 * s:.0f}" fill="#000" opacity="0.45" filter="url(#blur8)"/>
<rect x="{x:.0f}" y="{base - h:.0f}" width="{w:.0f}" height="{h:.0f}" fill="#2a1c14"/>
{boards}
<polygon points="{x - 20 * s:.0f},{base - h:.0f} {cx},{base - h - 90 * s:.0f} {x + w + 20 * s:.0f},{base - h:.0f}" fill="#1a110c"/>
<polygon points="{x - 22 * s:.0f},{base - h + 4 * s:.0f} {cx},{base - h - 98 * s:.0f} {x + w + 22 * s:.0f},{base - h + 4 * s:.0f} {x + w + 22 * s:.0f},{base - h - 6 * s:.0f} {cx},{base - h - 108 * s:.0f} {x - 22 * s:.0f},{base - h - 6 * s:.0f}" fill="#dfe6ef" opacity="0.85"/>
<rect x="{cx - 80 * s:.0f}" y="{base - h - 140 * s:.0f}" width="{16 * s:.0f}" height="{110 * s:.0f}" fill="#141414"/>
<rect x="{x + 30 * s:.0f}" y="{base - 180 * s:.0f}" width="{90 * s:.0f}" height="{180 * s:.0f}" fill="#20150f" stroke="#0e0a08" stroke-width="{4 * s:.0f}"/>
<circle cx="{x + 108 * s:.0f}" cy="{base - 90 * s:.0f}" r="{5 * s:.0f}" fill="#6a5a3a"/>
{window}
'''


def lake_night(sky_id="skyL"):
    return f'''
<rect width="{W}" height="{H}" fill="url(#{sky_id})"/>
{stars(170, 560)}
{moon(1380, 210, 80)}
{pines(640, "#0a0d16", 60, 70, 170)}
<rect x="0" y="636" width="{W}" height="20" fill="#0a0d16"/>
<rect x="0" y="650" width="{W}" height="430" fill="url(#ice)"/>
<g stroke="#9fb0c8" stroke-width="2" opacity="0.18" fill="none">
<path d="M100 760 L380 790 L520 760 L760 820"/><path d="M1200 900 L1420 860 L1600 920 L1880 880"/><path d="M300 1000 L620 960 L900 1030"/></g>
<ellipse cx="1380" cy="760" rx="160" ry="30" fill="#e8f0ff" opacity="0.10" filter="url(#blur30)"/>
'''


SKY_L = sky("skyL", "#04060d", "#14203a", "#2d3a58")
ICE = '''<linearGradient id="ice" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b4a66"/><stop offset="1" stop-color="#151c2c"/></linearGradient>'''

# S1 — the shack alone in the middle of the frozen lake
save("s1", svg(f'''
{lake_night()}
{shack(960, 830, 1.15)}
<g fill="#0c111c" opacity="0.6"><ellipse cx="930" cy="1060" rx="18" ry="8"/><ellipse cx="965" cy="1010" rx="16" ry="7"/><ellipse cx="935" cy="965" rx="14" ry="6"/><ellipse cx="962" cy="925" rx="12" ry="5"/><ellipse cx="940" cy="890" rx="10" ry="5"/></g>
<path d="M880 572 C870 520 900 480 880 430 C870 400 890 370 880 340" stroke="#aab3c8" stroke-width="16" fill="none" opacity="0.18" filter="url(#blur8)"/>
{glow(1040, 640, 180, "#ffb54a", 0.18)}
{fog(860, op=0.12)}
{snow(90, 0.5)}
''', SKY_L + ICE))

# S2 — inside: hole in the ice floor, lantern, the rule burned into the wall
plank = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="720" stroke="#140d09" stroke-width="5"/>' for x in range(0, W, 110))
save("s2", svg(f'''
<rect width="{W}" height="{H}" fill="#24170f"/>
{plank}
<rect x="0" y="720" width="{W}" height="360" fill="#1c130d"/>
<g stroke="#120c08" stroke-width="4">{''.join(f'<line x1="960" y1="720" x2="{x}" y2="1080"/>' for x in range(-900, 2900, 240))}</g>
<rect x="0" y="712" width="{W}" height="14" fill="#100a07"/>
{glow(960, 330, 360, "#ffb54a", 0.22)}
<!-- burned board with the rule -->
<rect x="700" y="160" width="520" height="250" rx="8" fill="#5a3d26"/>
<rect x="700" y="160" width="520" height="250" rx="8" fill="none" stroke="#2e1d12" stroke-width="10"/>
<g font-family="{SERIF}" fill="#1c0f08" text-anchor="middle" font-weight="bold">
<text x="960" y="230" font-size="38">IF THE LINE GOES</text>
<text x="960" y="282" font-size="38">DOWN AFTER DARK</text>
<text x="960" y="370" font-size="74" fill="#2a0806">CUT IT.</text></g>
<circle cx="720" cy="180" r="7" fill="#2a2a2a"/><circle cx="1200" cy="180" r="7" fill="#2a2a2a"/>
<!-- knife hanging -->
<path d="M1290 220 l14 0 l0 70 l-14 0z" fill="#3a2414"/><path d="M1290 290 l14 0 l-4 140 l-10 -20z" fill="#b8c2cc"/>
<!-- lantern hanging -->
<line x1="560" y1="0" x2="560" y2="260" stroke="#111" stroke-width="4"/>
<rect x="525" y="260" width="70" height="20" fill="#222"/><rect x="532" y="280" width="56" height="80" fill="#ffcf7a"/>
<rect x="525" y="360" width="70" height="16" fill="#222"/>
{glow(560, 320, 120, "#ffb54a", 0.7)}
<!-- the hole -->
<ellipse cx="960" cy="900" rx="230" ry="80" fill="#c9d6e6"/>
<ellipse cx="960" cy="905" rx="200" ry="64" fill="#04070c"/>
<ellipse cx="960" cy="905" rx="200" ry="64" fill="#1b2a3e" opacity="0.4"/>
<ellipse cx="930" cy="890" rx="60" ry="10" fill="#ffcf7a" opacity="0.25"/>
<!-- rod on a little stand -->
<line x1="1250" y1="820" x2="1000" y2="740" stroke="#1a1a1a" stroke-width="8"/>
<circle cx="1220" cy="812" r="22" fill="#383838"/>
<line x1="1000" y1="740" x2="975" y2="905" stroke="#d8dde4" stroke-width="2" opacity="0.8"/>
''', ""))

# S3 — dusk falling over the lake; staying past sunset
save("s3", svg(f'''
<rect width="{W}" height="{H}" fill="url(#skyD)"/>
{stars(50, 300, 0.4)}
<ellipse cx="960" cy="630" rx="900" ry="90" fill="#c4453a" opacity="0.35" filter="url(#blur60)"/>
{pines(640, "#0b0b12", 60, 60, 160)}
<rect x="0" y="636" width="{W}" height="20" fill="#0b0b12"/>
<rect x="0" y="650" width="{W}" height="430" fill="url(#iceD)"/>
<ellipse cx="960" cy="680" rx="700" ry="30" fill="#e07a5a" opacity="0.18" filter="url(#blur30)"/>
{shack(1000, 860, 1.25)}
<g fill="#0a0a10">{''.join(f'<ellipse cx="{x}" cy="{y}" rx="16" ry="7"/>' for x, y in [(820, 1060), (850, 1010), (830, 965), (865, 925), (850, 890)])}</g>
{glow(1090, 640, 170, "#ffb54a", 0.2)}
{fog(820, "#b08a9a", 0.10)}
''', sky("skyD", "#0a0c1c", "#3a2440", "#8a3a34") +
    '<linearGradient id="iceD" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a3a50"/><stop offset="1" stop-color="#15141f"/></linearGradient>'))

# S4 — the reel clicking, line pulled taut into the hole
save("s4", svg(f'''
<rect width="{W}" height="{H}" fill="#140d09"/>
{glow(700, 260, 300, "#ffb54a", 0.25)}
<rect x="0" y="560" width="{W}" height="520" fill="#1a120c"/>
<ellipse cx="960" cy="900" rx="330" ry="110" fill="#c9d6e6"/>
<ellipse cx="960" cy="905" rx="290" ry="90" fill="#04070c"/>
<ellipse cx="960" cy="905" rx="290" ry="90" fill="#16253a" opacity="0.4"/>
<!-- bent rod -->
<path d="M1500 560 C1300 520 1100 560 1010 700" stroke="#1c1c1c" stroke-width="14" fill="none" stroke-linecap="round"/>
<path d="M1500 560 C1300 520 1100 560 1010 700" stroke="#3a3a3a" stroke-width="5" fill="none" stroke-linecap="round"/>
<g transform="translate(1380 600)"><circle r="64" fill="#2e2e2e"/><circle r="50" fill="#444"/><circle r="10" fill="#777"/>
<line x1="0" y1="0" x2="54" y2="-30" stroke="#888" stroke-width="8" stroke-linecap="round"/></g>
<line x1="1010" y1="700" x2="960" y2="905" stroke="#e8edf3" stroke-width="3"/>
<!-- ripples -->
<ellipse cx="960" cy="905" rx="40" ry="10" fill="none" stroke="#7d93b0" stroke-width="2" opacity="0.6"/>
<ellipse cx="960" cy="905" rx="90" ry="24" fill="none" stroke="#7d93b0" stroke-width="2" opacity="0.35"/>
<!-- wall planks and lantern -->
<g stroke="#0d0806" stroke-width="5"><line x1="40" y1="0" x2="40" y2="560"/><line x1="150" y1="0" x2="150" y2="560"/><line x1="260" y1="0" x2="260" y2="560"/><line x1="370" y1="0" x2="370" y2="560"/><line x1="480" y1="0" x2="480" y2="560"/><line x1="590" y1="0" x2="590" y2="560"/><line x1="700" y1="0" x2="700" y2="560"/><line x1="810" y1="0" x2="810" y2="560"/><line x1="920" y1="0" x2="920" y2="560"/><line x1="1030" y1="0" x2="1030" y2="560"/><line x1="1140" y1="0" x2="1140" y2="560"/><line x1="1250" y1="0" x2="1250" y2="560"/><line x1="1360" y1="0" x2="1360" y2="560"/><line x1="1470" y1="0" x2="1470" y2="560"/><line x1="1580" y1="0" x2="1580" y2="560"/><line x1="1690" y1="0" x2="1690" y2="560"/><line x1="1800" y1="0" x2="1800" y2="560"/><line x1="1910" y1="0" x2="1910" y2="560"/></g>
<line x1="700" y1="0" x2="700" y2="200" stroke="#111" stroke-width="4"/>
<rect x="668" y="200" width="64" height="18" fill="#222"/><rect x="674" y="218" width="52" height="72" fill="#ffcf7a"/><rect x="668" y="290" width="64" height="14" fill="#222"/>
<!-- line spool tension marks -->
<g stroke="#e8edf3" stroke-width="2" opacity="0.5"><line x1="1040" y1="690" x2="1060" y2="680"/><line x1="1030" y1="720" x2="1052" y2="712"/></g>
''', ""))

# S5 — looking down into the hole: something pale rising toward the lantern light
save("s5", svg(f'''
<rect width="{W}" height="{H}" fill="#1a120c"/>
<ellipse cx="960" cy="560" rx="720" ry="470" fill="#c9d6e6"/>
<ellipse cx="960" cy="560" rx="660" ry="420" fill="url(#water)"/>
<ellipse cx="900" cy="300" rx="180" ry="40" fill="#ffcf7a" opacity="0.15" filter="url(#blur30)"/>
<line x1="960" y1="0" x2="960" y2="560" stroke="#e8edf3" stroke-width="3" opacity="0.8"/>
<g opacity="0.55" filter="url(#blur8)">
<ellipse cx="960" cy="640" rx="120" ry="150" fill="#bfc8cf"/>
<path d="M760 900 C820 760 1100 760 1160 900 Z" fill="#9aa4ad"/>
</g>
<g opacity="0.75"><ellipse cx="920" cy="620" rx="20" ry="12" fill="#0a0d12"/><ellipse cx="1000" cy="620" rx="20" ry="12" fill="#0a0d12"/></g>
<ellipse cx="960" cy="560" rx="660" ry="420" fill="none" stroke="#0a0f18" stroke-width="40" opacity="0.6" filter="url(#blur30)"/>
''', '''<radialGradient id="water" cx="0.5" cy="0.55" r="0.6"><stop offset="0" stop-color="#1c3048"/><stop offset="1" stop-color="#02050a"/></radialGradient>'''))

# S6 — it looks up (cut: closer, clearer face under the water)
save("s6", svg(f'''
<rect width="{W}" height="{H}" fill="#1a120c"/>
<ellipse cx="960" cy="560" rx="720" ry="470" fill="#c9d6e6"/>
<ellipse cx="960" cy="560" rx="660" ry="420" fill="url(#water2)"/>
<line x1="960" y1="0" x2="960" y2="420" stroke="#e8edf3" stroke-width="3" opacity="0.8"/>
<g opacity="0.85" filter="url(#blur8)">
<ellipse cx="960" cy="560" rx="170" ry="215" fill="#d3dadf"/>
<path d="M700 1000 C760 800 1160 800 1220 1000 Z" fill="#aab3bb"/>
</g>
<path d="M800 480 C820 380 1100 380 1120 480" fill="none" stroke="#2a3540" stroke-width="18" opacity="0.6" filter="url(#blur8)"/>
<ellipse cx="900" cy="540" rx="30" ry="18" fill="#05070a"/><ellipse cx="1020" cy="540" rx="30" ry="18" fill="#05070a"/>
<circle cx="905" cy="538" r="5" fill="#e8edf3" opacity="0.8"/><circle cx="1025" cy="538" r="5" fill="#e8edf3" opacity="0.8"/>
<ellipse cx="960" cy="668" rx="22" ry="14" fill="#1a2028" opacity="0.8"/>
<g stroke="#e8edf3" stroke-width="2" opacity="0.25" fill="none"><ellipse cx="960" cy="560" rx="260" ry="60"/><ellipse cx="960" cy="560" rx="420" ry="110"/></g>
<ellipse cx="960" cy="560" rx="660" ry="420" fill="none" stroke="#0a0f18" stroke-width="40" opacity="0.6" filter="url(#blur30)"/>
''', '''<radialGradient id="water2" cx="0.5" cy="0.5" r="0.6"><stop offset="0" stop-color="#243a54"/><stop offset="1" stop-color="#02050a"/></radialGradient>'''))

# S7 — cross-section: my boots on the ice, a pale hand knocking from underneath
save("s7", svg(f'''
<rect width="{W}" height="{H}" fill="#1c130d"/>
{glow(700, 200, 260, "#ffb54a", 0.25)}
<rect x="0" y="560" width="{W}" height="70" fill="#9fb4cc"/>
<rect x="0" y="560" width="{W}" height="8" fill="#e8f0ff"/>
<g stroke="#e8f0ff" stroke-width="2" opacity="0.5" fill="none"><path d="M880 568 L900 600 L870 625"/><path d="M1020 570 L1000 598 L1030 626"/></g>
<rect x="0" y="630" width="{W}" height="450" fill="url(#deep)"/>
<!-- boots and legs -->
<g fill="#16100e">
<path d="M800 0 L900 0 L905 470 L795 470 Z"/><path d="M1010 0 L1110 0 L1120 470 L1005 470 Z"/>
<path d="M780 470 L915 470 L920 520 C960 525 975 540 975 560 L770 560 Z" fill="#2a1a12"/>
<path d="M995 470 L1130 470 L1135 520 C1175 525 1190 540 1190 560 L990 560 Z" fill="#2a1a12"/>
<rect x="770" y="548" width="205" height="12" fill="#0c0807"/><rect x="990" y="548" width="200" height="12" fill="#0c0807"/>
</g>
<!-- pale figure under the ice, hand pressed up -->
<g opacity="0.9">
<ellipse cx="880" cy="850" rx="72" ry="92" fill="#b9c3cb"/>
<path d="M740 1080 C760 960 1060 950 1080 1080 Z" fill="#8d98a2"/>
<path d="M1030 990 C1060 880 1010 740 965 655" stroke="#a9b3bb" stroke-width="40" fill="none" stroke-linecap="round"/>
<path d="M935 640 C940 610 990 610 995 640 C1000 660 940 670 935 640 Z" fill="#cfd8de"/>
<g stroke="#cfd8de" stroke-width="12" stroke-linecap="round"><line x1="945" y1="635" x2="938" y2="632"/><line x1="985" y1="634" x2="992" y2="631"/></g>
</g>
<ellipse cx="852" cy="835" rx="14" ry="9" fill="#0a0d12"/><ellipse cx="908" cy="835" rx="14" ry="9" fill="#0a0d12"/>
<ellipse cx="960" cy="640" rx="90" ry="20" fill="#e8f0ff" opacity="0.35" filter="url(#blur8)"/>
''', '''<linearGradient id="deep" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a2c44"/><stop offset="1" stop-color="#020408"/></linearGradient>'''))

# S8 — morning: wet footprints out of the frozen hole, following mine to shore
steps_mine = [(1000, 1060), (960, 1000), (1010, 945), (975, 895), (1015, 850), (985, 810), (1010, 775), (990, 745), (1005, 720), (995, 700)]
steps_wet = "".join(f'<path d="M{x - 38} {y + 18} c-6 -24 18 -30 22 -8 c2 12 -4 20 -22 8z" fill="#1d2c40" opacity="0.9"/>'
                    f'<g fill="#1d2c40">{"".join(f"<circle cx=\"{x - 40 + i * 7}\" cy=\"{y - 4 - (i % 2) * 3}\" r=\"3.4\"/>" for i in range(5))}</g>'
                    for x, y in steps_mine)
save("s8", svg(f'''
<rect width="{W}" height="{H}" fill="url(#skyM)"/>
<ellipse cx="960" cy="620" rx="800" ry="120" fill="#e9d6c4" opacity="0.25" filter="url(#blur60)"/>
{pines(640, "#2b3140", 60, 60, 160)}
<rect x="0" y="636" width="{W}" height="20" fill="#2b3140"/>
<!-- my little house on the shore -->
<g fill="#22262f"><rect x="900" y="520" width="200" height="130"/><polygon points="880,525 1000,440 1120,525"/><rect x="1050" y="450" width="22" height="50"/></g>
<rect x="980" y="575" width="40" height="75" fill="#3a2a20"/><rect x="920" y="550" width="40" height="34" fill="#4a5060"/><rect x="1040" y="550" width="40" height="34" fill="#4a5060"/>
<rect x="0" y="650" width="{W}" height="430" fill="url(#iceM)"/>
<g fill="#7d8aa0" opacity="0.6">{''.join(f'<ellipse cx="{x + 25}" cy="{y}" rx="13" ry="6"/>' for x, y in steps_mine)}</g>
{steps_wet}
<!-- the hole, frozen smooth -->
<ellipse cx="1040" cy="1080" rx="200" ry="50" fill="#c9d6e6"/>
<ellipse cx="1040" cy="1080" rx="170" ry="38" fill="#8fa6c2"/>
{fog(680, "#d8dde8", 0.18)}
''', sky("skyM", "#5a6478", "#9aa0ae", "#c8bfb6") +
    '<linearGradient id="iceM" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b9c4d4"/><stop offset="1" stop-color="#7c889c"/></linearGradient>'))
