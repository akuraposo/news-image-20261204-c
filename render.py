#!/usr/bin/env python3
"""news-image-20261204 variant C: 'The day in a timeline'.

Concept: a big drawn lead scene (Kyiv at dusk, day of mourning) across the
top, with the lead story beside it, then the rest of the day as a
chronological timeline in three bands (morning Asia-Pacific, midday
Europe/Africa/Middle East, evening the Americas). Every story was first
reported on Friday 4 December 2026; dates are listed in README.md.

Drawn from scratch with Pillow. No network, no randomness, no timestamps:
the same code always writes the same bytes.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)

PAPER = (246, 241, 227)
INK = (25, 25, 25)
NAVY = (22, 35, 63)
NAVY_LT = (38, 54, 88)
GOLD = (201, 162, 39)
GOLD_LT = (232, 196, 90)
WHITE = (255, 255, 255)
CREAM = (250, 247, 236)
LINE = (216, 208, 186)
TEAL = (14, 107, 107)
BURG = (122, 31, 43)
FOREST = (46, 94, 46)

def wrap(text, fnt, max_w):
    """Greedy word wrap; returns list of lines fitting max_w."""
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def fit(text, fnt, max_w, max_lines=2):
    """Wrap and shrink the font size until it fits max_lines."""
    size = fnt.size
    while size > 10:
        lines = wrap(text, fnt, max_w)
        if len(lines) <= max_lines:
            return lines, fnt
        size -= 1
        fnt = font(fnt.path, size)
    return wrap(text, fnt, max_w)[:max_lines], fnt

# ---------------------------------------------------------------- icons
# Each icon draws a small flat pictogram inside a square of side s at
# (x, y) in colour c on the given ImageDraw. All are original primitives.

def ic_mountain(d, x, y, s, c):
    d.polygon([(x, y + s), (x + s * 0.35, y + s * 0.25), (x + s * 0.6, y + s * 0.6),
               (x + s * 0.8, y + s * 0.3), (x + s, y + s)], fill=c)
    d.ellipse([x + s * 0.68, y + s * 0.02, x + s * 0.9, y + s * 0.24], fill=c)

def ic_parliament(d, x, y, s, c):
    d.polygon([(x + s * 0.1, y + s * 0.45), (x + s * 0.5, y + s * 0.1),
               (x + s * 0.9, y + s * 0.45)], fill=c)
    d.rectangle([x + s * 0.08, y + s * 0.48, x + s * 0.92, y + s * 0.56], fill=c)
    for i in range(4):
        cx = x + s * (0.18 + i * 0.21)
        d.rectangle([cx, y + s * 0.6, cx + s * 0.08, y + s * 0.86], fill=c)
    d.rectangle([x + s * 0.05, y + s * 0.88, x + s * 0.95, y + s * 0.96], fill=c)

def ic_anchor(d, x, y, s, c):
    d.ellipse([x + s * 0.4, y + s * 0.05, x + s * 0.6, y + s * 0.25], outline=c, width=max(2, s // 14))
    d.rectangle([x + s * 0.47, y + s * 0.2, x + s * 0.53, y + s * 0.85], fill=c)
    d.rectangle([x + s * 0.25, y + s * 0.3, x + s * 0.75, y + s * 0.36], fill=c)
    d.arc([x + s * 0.12, y + s * 0.5, x + s * 0.88, y + s * 0.98], 0, 180, fill=c, width=max(2, s // 12))
    d.polygon([(x + s * 0.12, y + s * 0.72), (x + s * 0.3, y + s * 0.68), (x + s * 0.2, y + s * 0.86)], fill=c)
    d.polygon([(x + s * 0.88, y + s * 0.72), (x + s * 0.7, y + s * 0.68), (x + s * 0.8, y + s * 0.86)], fill=c)

def ic_pi(d, x, y, s, c):
    f = font("DejaVuSans-Bold.ttf", int(s * 0.85))
    d.text((x + s * 0.12, y - s * 0.06), "\u03c0", font=f, fill=c)

def ic_car(d, x, y, s, c):
    d.polygon([(x + s * 0.08, y + s * 0.62), (x + s * 0.2, y + s * 0.32),
               (x + s * 0.68, y + s * 0.32), (x + s * 0.9, y + s * 0.62)], fill=c)
    d.rectangle([x + s * 0.05, y + s * 0.58, x + s * 0.95, y + s * 0.78], fill=c)
    d.ellipse([x + s * 0.16, y + s * 0.72, x + s * 0.36, y + s * 0.92], fill=c)
    d.ellipse([x + s * 0.64, y + s * 0.72, x + s * 0.84, y + s * 0.92], fill=c)

def ic_gavel(d, x, y, s, c):
    d.line([x + s * 0.15, y + s * 0.85, x + s * 0.75, y + s * 0.25], fill=c, width=max(2, s // 12))
    d.rectangle([x + s * 0.6, y + s * 0.08, x + s * 0.95, y + s * 0.28], fill=c)
    d.rectangle([x + s * 0.05, y + s * 0.88, x + s * 0.5, y + s * 0.96], fill=c)

def ic_bat(d, x, y, s, c):
    d.line([x + s * 0.25, y + s * 0.9, x + s * 0.7, y + s * 0.15], fill=c, width=max(3, s // 10))
    d.ellipse([x + s * 0.72, y + s * 0.55, x + s * 0.95, y + s * 0.78], fill=c)
    d.ellipse([x + s * 0.1, y + s * 0.1, x + s * 0.28, y + s * 0.28], outline=c, width=max(2, s // 14))

def ic_waves(d, x, y, s, c):
    for j, yy in enumerate([0.3, 0.55, 0.8]):
        pts = []
        for i in range(9):
            px = x + s * i / 8
            py = y + s * yy + (s * 0.07 if i % 2 else -s * 0.07)
            pts.append((px, py))
        d.line(pts, fill=c, width=max(2, s // 12), joint="curve")

def ic_bus(d, x, y, s, c):
    d.rounded_rectangle([x + s * 0.05, y + s * 0.18, x + s * 0.95, y + s * 0.78], radius=s // 10, fill=c)
    d.rectangle([x + s * 0.12, y + s * 0.28, x + s * 0.88, y + s * 0.5], fill=PAPER)
    d.ellipse([x + s * 0.18, y + s * 0.74, x + s * 0.34, y + s * 0.9], fill=c)
    d.ellipse([x + s * 0.66, y + s * 0.74, x + s * 0.82, y + s * 0.9], fill=c)

def ic_chess(d, x, y, s, c):
    cell = s / 4
    for r in range(4):
        for col in range(4):
            if (r + col) % 2 == 0:
                d.rectangle([x + col * cell, y + r * cell,
                             x + (col + 1) * cell, y + (r + 1) * cell], fill=c)
    d.rectangle([x, y, x + s, y + s], outline=c, width=max(2, s // 16))

def ic_crack(d, x, y, s, c):
    pts = [(x + s * 0.5, y + s * 0.05), (x + s * 0.38, y + s * 0.3),
           (x + s * 0.6, y + s * 0.45), (x + s * 0.42, y + s * 0.65),
           (x + s * 0.55, y + s * 0.95)]
    d.line(pts, fill=c, width=max(2, s // 10), joint="curve")
    d.line([(x + s * 0.6, y + s * 0.45), (x + s * 0.85, y + s * 0.6)], fill=c, width=max(2, s // 12))
    d.line([(x + s * 0.42, y + s * 0.65), (x + s * 0.15, y + s * 0.8)], fill=c, width=max(2, s // 12))

def ic_flame(d, x, y, s, c):
    d.polygon([(x + s * 0.5, y + s * 0.05), (x + s * 0.78, y + s * 0.4),
               (x + s * 0.68, y + s * 0.55), (x + s * 0.88, y + s * 0.6),
               (x + s * 0.72, y + s * 0.92), (x + s * 0.28, y + s * 0.92),
               (x + s * 0.12, y + s * 0.6), (x + s * 0.32, y + s * 0.55),
               (x + s * 0.22, y + s * 0.4)], fill=c)

def ic_doc(d, x, y, s, c):
    d.rectangle([x + s * 0.2, y + s * 0.08, x + s * 0.8, y + s * 0.92], outline=c, width=max(2, s // 14))
    for i, yy in enumerate([0.3, 0.48, 0.66]):
        d.line([x + s * 0.32, y + s * yy, x + s * 0.68, y + s * yy], fill=c, width=max(2, s // 14))

def ic_bolt(d, x, y, s, c):
    d.polygon([(x + s * 0.58, y + s * 0.03), (x + s * 0.22, y + s * 0.55),
               (x + s * 0.48, y + s * 0.55), (x + s * 0.38, y + s * 0.97),
               (x + s * 0.78, y + s * 0.42), (x + s * 0.52, y + s * 0.42)], fill=c)

def ic_medal(d, x, y, s, c):
    d.polygon([(x + s * 0.3, y + s * 0.05), (x + s * 0.7, y + s * 0.05),
               (x + s * 0.6, y + s * 0.42), (x + s * 0.4, y + s * 0.42)], fill=c)
    d.ellipse([x + s * 0.18, y + s * 0.42, x + s * 0.82, y + s * 0.98], outline=c, width=max(2, s // 12))
    d.text((x + s * 0.38, y + s * 0.5), "1", font=font("DejaVuSans-Bold.ttf", int(s * 0.32)), fill=c)

def ic_globe(d, x, y, s, c):
    d.ellipse([x + s * 0.06, y + s * 0.06, x + s * 0.94, y + s * 0.94], outline=c, width=max(2, s // 12))
    d.ellipse([x + s * 0.3, y + s * 0.06, x + s * 0.7, y + s * 0.94], outline=c, width=max(1, s // 20))
    d.line([x + s * 0.06, y + s * 0.5, x + s * 0.94, y + s * 0.5], fill=c, width=max(1, s // 20))

def ic_tent(d, x, y, s, c):
    d.polygon([(x + s * 0.5, y + s * 0.08), (x + s * 0.95, y + s * 0.9),
               (x + s * 0.05, y + s * 0.9)], fill=c)
    d.polygon([(x + s * 0.5, y + s * 0.55), (x + s * 0.68, y + s * 0.9),
               (x + s * 0.32, y + s * 0.9)], fill=PAPER)

def ic_tree(d, x, y, s, c):
    d.polygon([(x + s * 0.5, y + s * 0.02), (x + s * 0.82, y + s * 0.5),
               (x + s * 0.18, y + s * 0.5)], fill=c)
    d.polygon([(x + s * 0.5, y + s * 0.28), (x + s * 0.9, y + s * 0.78),
               (x + s * 0.1, y + s * 0.78)], fill=c)
    d.rectangle([x + s * 0.44, y + s * 0.78, x + s * 0.56, y + s * 0.96], fill=c)

def ic_flag(d, x, y, s, c):
    d.rectangle([x + s * 0.2, y + s * 0.08, x + s * 0.26, y + s * 0.94], fill=c)
    d.polygon([(x + s * 0.26, y + s * 0.1), (x + s * 0.9, y + s * 0.24),
               (x + s * 0.26, y + s * 0.44)], fill=c)

def ic_pin(d, x, y, s, c):
    d.ellipse([x + s * 0.2, y + s * 0.05, x + s * 0.8, y + s * 0.65], fill=c)
    d.polygon([(x + s * 0.5, y + s * 0.55), (x + s * 0.32, y + s * 0.92),
               (x + s * 0.68, y + s * 0.92)], fill=c)
    d.ellipse([x + s * 0.38, y + s * 0.2, x + s * 0.62, y + s * 0.44], fill=PAPER)

def ic_columns(d, x, y, s, c):
    d.polygon([(x + s * 0.05, y + s * 0.3), (x + s * 0.5, y + s * 0.05),
               (x + s * 0.95, y + s * 0.3)], fill=c)
    for i in range(3):
        cx = x + s * (0.16 + i * 0.3)
        d.rectangle([cx, y + s * 0.38, cx + s * 0.1, y + s * 0.82], fill=c)
    d.rectangle([x + s * 0.05, y + s * 0.86, x + s * 0.95, y + s * 0.94], fill=c)

def ic_shield(d, x, y, s, c):
    d.polygon([(x + s * 0.1, y + s * 0.1), (x + s * 0.9, y + s * 0.1),
               (x + s * 0.9, y + s * 0.55), (x + s * 0.5, y + s * 0.95),
               (x + s * 0.1, y + s * 0.55)], fill=c)
    d.line([x + s * 0.36, y + s * 0.5, x + s * 0.48, y + s * 0.66, x + s * 0.68, y + s * 0.32],
           fill=PAPER, width=max(2, s // 10), joint="curve")

def ic_bird(d, x, y, s, c):
    d.ellipse([x + s * 0.15, y + s * 0.45, x + s * 0.6, y + s * 0.8], fill=c)
    d.ellipse([x + s * 0.5, y + s * 0.3, x + s * 0.78, y + s * 0.58], fill=c)
    d.polygon([(x + s * 0.76, y + s * 0.38), (x + s * 0.95, y + s * 0.44),
               (x + s * 0.76, y + s * 0.5)], fill=c)
    d.arc([x + s * 0.05, y + s * 0.15, x + s * 0.45, y + s * 0.5], 200, 340, fill=c, width=max(2, s // 12))

def ic_scales(d, x, y, s, c):
    d.rectangle([x + s * 0.47, y + s * 0.08, x + s * 0.53, y + s * 0.85], fill=c)
    d.line([x + s * 0.15, y + s * 0.2, x + s * 0.85, y + s * 0.2], fill=c, width=max(2, s // 12))
    d.polygon([(x + s * 0.05, y + s * 0.55), (x + s * 0.25, y + s * 0.55),
               (x + s * 0.15, y + s * 0.35)], outline=c, width=max(2, s // 14))
    d.polygon([(x + s * 0.75, y + s * 0.55), (x + s * 0.95, y + s * 0.55),
               (x + s * 0.85, y + s * 0.35)], outline=c, width=max(2, s // 14))
    d.rectangle([x + s * 0.3, y + s * 0.88, x + s * 0.7, y + s * 0.95], fill=c)

def ic_chip(d, x, y, s, c):
    d.rectangle([x + s * 0.25, y + s * 0.25, x + s * 0.75, y + s * 0.75], fill=c)
    for i in range(3):
        d.line([x + s * (0.33 + i * 0.17), y + s * 0.08, x + s * (0.33 + i * 0.17), y + s * 0.25], fill=c, width=max(2, s // 14))
        d.line([x + s * (0.33 + i * 0.17), y + s * 0.75, x + s * (0.33 + i * 0.17), y + s * 0.92], fill=c, width=max(2, s // 14))
        d.line([x + s * 0.08, y + s * (0.33 + i * 0.17), x + s * 0.25, y + s * (0.33 + i * 0.17)], fill=c, width=max(2, s // 14))
        d.line([x + s * 0.75, y + s * (0.33 + i * 0.17), x + s * 0.92, y + s * (0.33 + i * 0.17)], fill=c, width=max(2, s // 14))
    d.rectangle([x + s * 0.4, y + s * 0.4, x + s * 0.6, y + s * 0.6], fill=PAPER)

def ic_megaphone(d, x, y, s, c):
    d.polygon([(x + s * 0.1, y + s * 0.42), (x + s * 0.55, y + s * 0.2),
               (x + s * 0.55, y + s * 0.72), (x + s * 0.1, y + s * 0.55)], fill=c)
    d.polygon([(x + s * 0.55, y + s * 0.2), (x + s * 0.92, y + s * 0.05),
               (x + s * 0.92, y + s * 0.9), (x + s * 0.55, y + s * 0.72)], outline=c, width=max(2, s // 12))
    d.rectangle([x + s * 0.22, y + s * 0.55, x + s * 0.38, y + s * 0.9], fill=c)

def ic_ballot(d, x, y, s, c):
    d.rectangle([x + s * 0.18, y + s * 0.1, x + s * 0.82, y + s * 0.9], outline=c, width=max(2, s // 14))
    d.line([x + s * 0.32, y + s * 0.52, x + s * 0.46, y + s * 0.68, x + s * 0.68, y + s * 0.32],
           fill=c, width=max(2, s // 10), joint="curve")

ICONS = {
    "mountain": ic_mountain, "parliament": ic_parliament, "anchor": ic_anchor,
    "pi": ic_pi, "car": ic_car, "gavel": ic_gavel, "bat": ic_bat,
    "waves": ic_waves, "bus": ic_bus, "chess": ic_chess, "crack": ic_crack,
    "flame": ic_flame, "doc": ic_doc, "bolt": ic_bolt, "medal": ic_medal,
    "globe": ic_globe, "tent": ic_tent, "tree": ic_tree, "flag": ic_flag,
    "pin": ic_pin, "columns": ic_columns, "shield": ic_shield, "bird": ic_bird,
    "scales": ic_scales, "chip": ic_chip, "megaphone": ic_megaphone,
    "ballot": ic_ballot,
}

# ---------------------------------------------------------------- stories
# (region, icon, headline, subline). Headlines are short on purpose: the
# image is judged at ~510px wide, so every headline must read in one line.
LEAD = {
    "kicker": "LEAD  ·  UKRAINE",
    "headline": "KYIV MOURNS AS\nSTRIKES KILL 13",
    "sub": "A day of mourning is declared after two days of Russian attacks on the capital — a mall hit, the opera damaged, homes dark as winter sets in.",
}
SIDEBAR = [
    ("UN VOTE", "91 nations demand return of Ukrainian children",
     "General Assembly backs the call; Russia votes no."),
    ("BERLIN", "Germany summons the Russian envoy",
     "Its Kyiv embassy was damaged by a drone blast."),
]
# band: (title, colour, [(region, icon, headline, subline), ...])
BANDS = [
    ("MORNING  ·  ASIA & PACIFIC", TEAL, [
        ("INDONESIA", "mountain", "Unrest kills 38 in Papua amid protests",
         "Violence follows independence-anniversary marches."),
        ("INDIA", "parliament", "Parliament passes women's reservation bills",
         "Delimitation and quota bills clear both houses."),
        ("MIDDLE EAST", "anchor", "Syrian naval chief killed in Saudi exercise",
         "Four officers die in a joint training accident."),
        ("EAST ASIA", "pi", "AI 'proves' Riemann Hypothesis, $1m in doubt",
         "Clay Institute weighs a prize for a machine proof."),
        ("EAST ASIA", "car", "South Korea bets big on EVs to 2030",
         "Tax credits and battery swaps for 2m cars a year."),
        ("INDONESIA", "gavel", "Anti-graft day marked in five provinces",
         "KPK takes World Anti-Corruption Day on the road."),
        ("INDIA", "bat", "Abhishek Sharma stars as Punjab rout Mumbai",
         "Big win in the T20 Super League."),
        ("ASIA", "waves", "Nepal flood toll rises to 5,366",
         "August disaster authority updates the missing."),
        ("ASIA", "bus", "Myanmar bus crash kills 24",
         "School bus plunges into a ravine."),
        ("EAST ASIA", "chess", "Gukesh draws, trails Sindarov 4.5–2.5",
         "World Chess Championship, Game 7 in Geneva."),
    ]),
    ("MIDDAY  ·  EUROPE, AFRICA & THE MIDDLE EAST", BURG, [
        ("EUROPE", "crack", "Magnitude 5.5 quake shakes central Turkey",
         "Tremor strikes Çorum province."),
        ("EUROPE", "flame", "EU summer weather losses hit €112bn",
         "Heat, drought and floods cost double 2025."),
        ("EUROPE", "doc", "UK asylum rules 'could cost £1bn'",
         "Refugee Council warns over Mahmood's plans."),
        ("EUROPE", "bolt", "German EV sales pass hybrids in November",
         "Pure electrics boom as combustion falls."),
        ("EUROPE", "medal", "Norway moves to axe Nobel committee chief",
         "Ruling party targets the Peace Prize panel."),
        ("WORLD", "globe", "Strongest El Niño on record set to peak",
         "UN warns of a December–January peak."),
        ("MIDDLE EAST", "tent", "UN chief: stop blocking aid to Gaza",
         "Child drowns as storms flood tent camps."),
        ("MIDDLE EAST", "tree", "Palestinians light Christmas tree",
         "Celebration follows settler church vandalism."),
        ("MIDDLE EAST", "flag", "Pakistan PM to visit Tehran on Friday",
         "Trip amid US–Iran mediation efforts."),
        ("AFRICA", "pin", "DRC–Uganda rift strains joint operations",
         "Tensions rise over the eastern Congo force."),
        ("MIDDLE EAST", "columns", "Eisenkot faces 6 Dec deadline to form govt",
         "Coalition talks race the clock in Israel."),
        ("MIDDLE EAST", "shield", "Israel approves Gaza stabilisation force",
         "Limited international deployment gets the nod."),
    ]),
    ("EVENING  ·  THE AMERICAS", FOREST, [
        ("S. AMERICA", "tree", "Amazon crime reaches 423 municipalities",
         "Drug factions now in over half the region."),
        ("S. AMERICA", "flag", "Ecuador condemns murder of journalist",
         "Tomás Beltrán killed; press freedom outcry."),
        ("N. AMERICA", "bird", "Second Oregon dairy worker catches H5N1",
         "Bird flu case confirmed in the US."),
        ("N. AMERICA", "scales", "Court clears execution of Fort Hood gunman",
         "Appeals ruling lifts the stay on Nidal Hasan."),
        ("N. AMERICA", "chip", "Nvidia chief grilled in US Senate",
         "Huang faces chip-diversion questions."),
        ("N. AMERICA", "megaphone", "Rubio warns Ukraine war could spill over",
         "US secretary speaks at NATO meeting."),
        ("N. AMERICA", "ballot", "Québec tables its own eviction bill",
         "Opposition acts as moratorium is extended."),
    ]),
]

# ---------------------------------------------------------------- lead scene
def draw_lead_scene(d, x0, y0, x1, y1):
    """Kyiv at dusk: gradient sky, golden domes, opera house, smoke,
    candle flames along the bottom. All flat vector shapes."""
    w, h = x1 - x0, y1 - y0
    top = (24, 38, 74)
    mid = (74, 78, 122)
    hor = (214, 122, 58)
    for i in range(h):
        t = i / max(1, h - 1)
        if t < 0.55:
            u = t / 0.55
            c = tuple(int(top[k] + (mid[k] - top[k]) * u) for k in range(3))
        else:
            u = (t - 0.55) / 0.45
            c = tuple(int(mid[k] + (hor[k] - mid[k]) * u) for k in range(3))
        d.line([(x0, y0 + i), (x1, y0 + i)], fill=c)
    # low sun (kept clear of the church domes and the opera roof)
    d.ellipse([x0 + w * 0.74, y0 + h * 0.34, x0 + w * 0.84, y0 + h * 0.50], fill=(240, 178, 90))
    # distant skyline silhouettes
    sil = (30, 32, 52)
    d.rectangle([x0, y0 + h * 0.62, x0 + w * 0.14, y0 + h * 0.86], fill=sil)
    d.rectangle([x0 + w * 0.16, y0 + h * 0.55, x0 + w * 0.30, y0 + h * 0.86], fill=sil)
    d.rectangle([x0 + w * 0.86, y0 + h * 0.58, x0 + w, y0 + h * 0.86], fill=sil)
    # golden-domed church (St Sophia-like), lighter body so it reads at dusk
    bx, bw = x0 + w * 0.34, w * 0.30
    d.rectangle([bx, y0 + h * 0.52, bx + bw, y0 + h * 0.86], fill=(76, 86, 130))
    for j, cx in enumerate([0.16, 0.5, 0.84]):
        dx = bx + bw * cx
        d.rectangle([dx - bw * 0.055, y0 + h * 0.40, dx + bw * 0.055, y0 + h * 0.54], fill=(76, 86, 130))
        d.ellipse([dx - bw * 0.085, y0 + h * 0.28, dx + bw * 0.085, y0 + h * 0.44], fill=(238, 186, 70))
        d.line([dx, y0 + h * 0.19, dx, y0 + h * 0.28], fill=(238, 186, 70), width=3)
        d.line([dx - 5, y0 + h * 0.22, dx + 5, y0 + h * 0.22], fill=(238, 186, 70), width=2)
    # opera house block with columns
    ox, ow = x0 + w * 0.68, w * 0.20
    d.rectangle([ox, y0 + h * 0.66, ox + ow, y0 + h * 0.86], fill=(66, 66, 88))
    d.polygon([(ox - 6, y0 + h * 0.66), (ox + ow / 2, y0 + h * 0.56), (ox + ow + 6, y0 + h * 0.66)], fill=(88, 88, 112))
    for i in range(4):
        cx = ox + ow * (0.14 + i * 0.24)
        d.rectangle([cx, y0 + h * 0.68, cx + ow * 0.07, y0 + h * 0.84], fill=(200, 196, 180))
    # lit windows
    for i in range(5):
        wx = bx + bw * (0.08 + i * 0.17)
        d.rectangle([wx, y0 + h * 0.62, wx + 7, y0 + h * 0.72], fill=(240, 200, 110))
    # smoke columns rising from the city (small, high, light grey)
    for sx, sw in [(0.10, 20), (0.55, 26), (0.93, 18)]:
        cx = x0 + w * sx
        for j in range(3):
            yy = y0 + h * (0.42 - j * 0.12)
            rr = sw * (0.5 + j * 0.3)
            d.ellipse([cx - rr, yy - rr * 0.5, cx + rr, yy + rr * 0.5], fill=(148, 144, 140))
    # foreground ground + row of candles
    d.rectangle([x0, y0 + h * 0.86, x1, y1], fill=(16, 18, 30))
    for i in range(9):
        cx = x0 + w * (0.06 + i * 0.11)
        d.rectangle([cx - 3, y0 + h * 0.90, cx + 3, y0 + h * 0.985], fill=(236, 232, 220))
        d.ellipse([cx - 4, y0 + h * 0.855, cx + 4, y0 + h * 0.895], fill=(240, 180, 60))

# ---------------------------------------------------------------- layout
def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead (0..84)
    d.rectangle([0, 0, W, 84], fill=NAVY)
    d.rectangle([0, 84, W, 88], fill=GOLD)
    d.text((28, 16), "THE WORLD IN ONE DAY", font=SERIF_B(40), fill=CREAM)
    d.text((28, 62), "32 STORIES  ·  11 REGIONS  ·  ONE DAY", font=SANS_B(13), fill=GOLD_LT)
    d.text((W - 28, 12), "FRIDAY", font=SANS_B(20), fill=GOLD_LT, anchor="ra")
    d.text((W - 28, 36), "4 DECEMBER 2026", font=SERIF_B(26), fill=WHITE, anchor="ra")

    # ---- lead panel (88..384)
    LX0, LY0, LY1 = 0, 88, 384
    TX0 = 600  # text column starts here
    draw_lead_scene(d, LX0, LY0, TX0, LY1)
    d.rectangle([TX0, LY0, W, LY1], fill=NAVY)
    d.rectangle([TX0, LY0, TX0 + 4, LY1], fill=GOLD)
    tx = TX0 + 24
    d.text((tx, LY0 + 12), LEAD["kicker"], font=SANS_B(13), fill=GOLD_LT)
    y = LY0 + 34
    for line in LEAD["headline"].split("\n"):
        d.text((tx, y), line, font=SANS_B(32), fill=WHITE)
        y += 37
    y += 4
    for line in wrap(LEAD["sub"], SANS(14), W - tx - 22):
        d.text((tx, y), line, font=SANS(14), fill=(214, 220, 232))
        y += 18
    y += 6
    d.line([(tx, y), (W - 22, y)], fill=NAVY_LT, width=2)
    y += 6
    for kick, head, sub in SIDEBAR:
        d.text((tx, y), kick, font=SANS_B(11), fill=GOLD_LT)
        y += 14
        for line in wrap(head, SANS_B(15), W - tx - 22):
            d.text((tx, y), line, font=SANS_B(15), fill=WHITE)
            y += 18
        d.text((tx, y), sub, font=SANS(12), fill=(178, 186, 202))
        y += 14
        y += 4

    # ---- timeline bands (384..996): 3 x (28 header + rows x 34 chip + 6 pad)
    band_y = 384
    col_w = (W - 48) // 2
    for title, colour, stories in BANDS:
        n = len(stories)
        per_col = (n + 1) // 2
        chip_h = 34
        band_h = 28 + per_col * chip_h + 6
        # header
        d.rectangle([0, band_y, W, band_y + 28], fill=colour)
        d.text((24, band_y + 6), title, font=SANS_B(15), fill=WHITE)
        d.text((W - 24, band_y + 7), "4 DEC 2026", font=SANS_B(12), fill=(255, 255, 255), anchor="ra")
        # spine
        d.line([(14, band_y + 28), (14, band_y + band_h)], fill=colour, width=3)
        cy = band_y + 32
        for col in range(2):
            cx = 24 + col * col_w
            for row in range(per_col):
                idx = col * per_col + row
                if idx >= n:
                    break
                region, icon, head, sub = stories[idx]
                top = cy + row * chip_h
                d.rectangle([cx, top, cx + col_w - 8, top + chip_h - 4], fill=WHITE,
                            outline=LINE, width=1)
                # icon tile
                d.rectangle([cx + 4, top + 3, cx + 34, top + chip_h - 7], fill=colour)
                ICONS[icon](d, cx + 7, top + 6, 24, WHITE)
                tx2 = cx + 42
                tw = col_w - 8 - 42 - 8
                lines, fnt = fit(head, SANS_B(15), tw, max_lines=1)
                d.text((tx2, top + 2), lines[0], font=fnt, fill=INK)
                # subline: coloured region tag + grey detail
                ry = top + 19
                d.text((tx2, ry), region + "  ·  ", font=SANS_B(10), fill=colour)
                rw = SANS_B(10).getlength(region + "  ·  ")
                d.text((tx2 + rw, ry), sub, font=SANS(11), fill=(96, 96, 96))
                d.ellipse([9, top + chip_h // 2 - 4, 19, top + chip_h // 2 + 6], fill=colour)
        band_y += band_h

    # ---- footer (996..1024)
    d.rectangle([0, 996, W, H], fill=NAVY)
    d.text((24, 1004), "Stories first reported Friday 4 December 2026  ·  Drawn entirely in code  ·  news-image-20261204",
           font=SANS(11), fill=(200, 206, 216))
    return img

def render_to(path):
    img = render()
    img.save(path, format="PNG", optimize=True)

if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    render_to(out)
    print("wrote", out)
