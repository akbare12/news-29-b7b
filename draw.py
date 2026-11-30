#!/usr/bin/env python3
"""Render the news-image entry for Sunday 29 November 2026 (news-29, b7b).

Deterministic PIL drawing: 1024x1024 PNG, no network, no timestamps,
no randomness. Run: python3 draw.py  ->  entry.png beside this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BASE = os.path.dirname(os.path.abspath(__file__))
FD = "/usr/share/fonts/truetype/dejavu"

NAVY = (15, 42, 74)
NAVY2 = (23, 63, 105)
INK = (24, 24, 24)
GREY = (90, 90, 90)
LIGHT = (242, 240, 234)
PAPER = (253, 251, 246)
RED = (200, 30, 30)
GOLD = (201, 162, 39)
GREEN = (26, 127, 55)
BLUE = (31, 93, 176)
SKY = (178, 214, 235)
SEA = (146, 190, 220)


def font(size, bold=False, serif=False, italic=False):
    name = "DejaVuSerif-Bold.ttf" if (serif and bold) else \
        "DejaVuSerif.ttf" if serif else \
        "DejaVuSans-Bold.ttf" if bold else \
        "DejaVuSans.ttf"
    if italic and not serif:
        name = "DejaVuSans-Oblique.ttf"
    if italic and serif:
        name = "DejaVuSerif-Italic.ttf"
    try:
        return ImageFont.truetype(os.path.join(FD, name), size)
    except OSError:
        return ImageFont.truetype(os.path.join(FD, "DejaVuSans.ttf"), size)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, width, fill=INK, leading=None, max_lines=None):
    lines = wrap(draw, text, fnt, width)
    if max_lines:
        lines = lines[:max_lines]
    lh = leading or int(fnt.size * 1.18)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def chip(draw, x, y, label, fnt, bg, fg=(255, 255, 255), pad=4):
    w = int(draw.textlength(label, font=fnt)) + pad * 2
    draw.rectangle([x, y, x + w, y + fnt.size + pad], fill=bg)
    draw.text((x + pad, y + 1), label, font=fnt, fill=fg)
    return w


def badge_color(badge):
    return {"OFFICIAL": NAVY, "CONFIRMED": (21, 94, 46), "REPORTED": (176, 106, 0),
            "CLAIM": (178, 24, 24)}.get(badge, NAVY)


def scene_sky(draw, x, y, w, h, top, bot):
    for i in range(h):
        t = i / max(h - 1, 1)
        c = tuple(int(top[k] + (bot[k] - top[k]) * t) for k in range(3))
        draw.line([(x, y + i), (x + w, y + i)], fill=c)


def sun(draw, cx, cy, r, col=(250, 204, 72)):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col, outline=(230, 170, 40))


def building(draw, x, y, w, h, col=(232, 224, 200), roof=(176, 52, 44)):
    draw.polygon([(x, y + 14), (x + w / 2, y), (x + w, y + 14)], fill=roof)
    draw.rectangle([x, y + 14, x + w, y + h], fill=col, outline=(150, 140, 115))
    n = max(2, int(w // 16))
    for i in range(n):
        cx = x + 6 + i * (w - 12) / max(n - 1, 1)
        draw.rectangle([cx - 3, y + 20, cx + 3, y + h - 4], fill=(250, 246, 232),
                       outline=(150, 140, 115))


def ship(draw, x, y, w, hull=(150, 40, 32), deck=(240, 240, 240)):
    draw.polygon([(x, y), (x + w, y), (x + w - 8, y + 12), (x + 8, y + 12)], fill=hull)
    draw.rectangle([x + w * 0.25, y - 10, x + w * 0.7, y], fill=deck, outline=(120, 120, 120))
    draw.rectangle([x + w * 0.45, y - 18, x + w * 0.55, y - 10], fill=(60, 60, 60))


def rocket(draw, x, y, h, col=(235, 235, 235)):
    w = 14
    draw.polygon([(x, y - h), (x + w / 2, y - h - 14), (x + w, y - h)], fill=(200, 40, 40))
    draw.rectangle([x, y - h, x + w, y], fill=col, outline=(120, 120, 120))
    draw.polygon([(x, y), (x - 8, y + 12), (x, y + 6)], fill=(240, 120, 40))
    draw.polygon([(x + w, y), (x + w + 8, y + 12), (x + w, y + 6)], fill=(240, 120, 40))
    draw.polygon([(x + 2, y + 2), (x + w / 2, y + 22), (x + w - 2, y + 2)], fill=(255, 200, 60))


def dome(draw, x, y, w, h, col=(201, 162, 39)):
    draw.rectangle([x, y + h * 0.45, x + w, y + h], fill=(235, 228, 210),
                   outline=(150, 140, 115))
    draw.pieslice([x + w * 0.15, y, x + w * 0.85, y + h * 0.9], 180, 360, fill=col)
    draw.line([(x + w / 2, y - 6), (x + w / 2, y + 2)], fill=col, width=2)

def draw_scene(draw, key, x, y, w, h):
    """A small drawn mini-scene for one card, inside box (x,y,w,h)."""
    scene_sky(draw, x, y, w, h, SKY, (232, 240, 244))
    if key == "spain":
        draw.rectangle([x, y + h - 16, x + w, y + h], fill=(120, 150, 110))
        # seat semicircle, left of the parliament building (clear of the badge)
        cx, cy, r = x + 48, y + 32, 22
        for (a0, a1, col) in [(180, 236, BLUE), (236, 262, GREEN),
                              (262, 316, (200, 40, 40)), (316, 360, (150, 150, 150))]:
            draw.pieslice([cx - r, cy - r, cx + r, cy + r], a0, a1, fill=col)
        draw.text((cx - 10, cy - 6), "186", font=font(11, bold=True), fill=NAVY)
        building(draw, x + 78, y + h - 52, w - 86, 36)
    elif key == "hormuz":
        draw.rectangle([x, y + h * 0.55, x + w, y + h], fill=SEA)
        for i in range(3):
            draw.line([(x, y + h * 0.62 + i * 7), (x + w, y + h * 0.62 + i * 7)],
                      fill=(255, 255, 255), width=1)
        ship(draw, x + 6, y + h * 0.42, 34)
        ship(draw, x + w // 2 - 10, y + h * 0.58, 30, hull=(90, 90, 90))
        ship(draw, x + w - 44, y + h * 0.40, 32)
        for (mx, my) in [(x + w * 0.3, y + h * 0.75), (x + w * 0.7, y + h * 0.8)]:
            draw.ellipse([mx - 4, my - 4, mx + 4, my + 4], outline=(40, 40, 40), width=2)
            draw.line([(mx - 6, my), (mx + 6, my)], fill=(40, 40, 40), width=1)
            draw.line([(mx, my - 6), (mx, my + 6)], fill=(40, 40, 40), width=1)
        sun(draw, x + w - 14, y + 12, 9)
    elif key == "crete":
        draw.rectangle([x, y + h * 0.6, x + w, y + h], fill=(64, 130, 190))
        for i in range(3):
            draw.line([(x, y + h * 0.68 + i * 8), (x + w, y + h * 0.68 + i * 8)],
                      fill=(255, 255, 255), width=1)
        # small boat crowded with people
        draw.polygon([(x + 8, y + h * 0.5), (x + w - 8, y + h * 0.5),
                      (x + w - 16, y + h * 0.62), (x + 16, y + h * 0.62)], fill=(120, 60, 30))
        for i in range(7):
            px = x + 16 + i * (w - 32) / 6
            draw.ellipse([px - 3, y + h * 0.38, px + 3, y + h * 0.46], fill=(40, 40, 40))
            draw.rectangle([px - 3, y + h * 0.46, px + 3, y + h * 0.52], fill=(240, 120, 60))
        draw.polygon([(x + w - 30, y + h * 0.55), (x + w - 4, y + h * 0.55),
                      (x + w - 4, y + h * 0.72)], fill=(190, 180, 150))
        sun(draw, x + 14, y + 12, 9)
    elif key == "kyiv":
        draw.rectangle([x, y + h - 14, x + w, y + h], fill=(110, 150, 90))
        # dove
        draw.ellipse([x + w * 0.3, y + 14, x + w * 0.7, y + 30], fill=(255, 255, 255))
        draw.ellipse([x + w * 0.62, y + 10, x + w * 0.78, y + 22], fill=(255, 255, 255))
        draw.polygon([(x + w * 0.74, y + 16), (x + w * 0.92, y + 12), (x + w * 0.92, y + 20)],
                     fill=(240, 180, 40))
        draw.polygon([(x + w * 0.3, y + 22), (x + w * 0.12, y + 16), (x + w * 0.14, y + 30)],
                     fill=(255, 255, 255))
        # olive branch
        draw.line([(x + 8, y + h - 18), (x + w * 0.45, y + h - 30)], fill=GREEN, width=2)
        for i in range(3):
            draw.ellipse([x + 10 + i * 12, y + h - 30 - i * 3, x + 18 + i * 12, y + h - 22 - i * 3],
                         fill=GREEN)
        # front line: two flags
        draw.line([(x + w - 22, y + h - 34), (x + w - 22, y + h - 14)], fill=(60, 60, 60), width=2)
        draw.rectangle([x + w - 22, y + h - 34, x + w - 6, y + h - 26], fill=BLUE)
        draw.rectangle([x + w - 22, y + h - 26, x + w - 6, y + h - 18], fill=(250, 204, 72))
    elif key == "shenzhou":
        scene_sky(draw, x, y, w, h, (30, 40, 70), (90, 110, 160))
        for (sx, sy) in [(x + 12, y + 8), (x + w - 16, y + 14), (x + w * 0.6, y + 6)]:
            draw.ellipse([sx - 1, sy - 1, sx + 1, sy + 1], fill=(255, 255, 255))
        # parachute + capsule
        draw.pieslice([x + w / 2 - 22, y + 4, x + w / 2 + 22, y + 26], 180, 360, fill=(230, 60, 40))
        draw.line([(x + w / 2 - 18, y + 16), (x + w / 2 - 6, y + 34)], fill=(255, 255, 255), width=1)
        draw.line([(x + w / 2 + 18, y + 16), (x + w / 2 + 6, y + 34)], fill=(255, 255, 255), width=1)
        draw.rounded_rectangle([x + w / 2 - 8, y + 32, x + w / 2 + 8, y + 46], 4, fill=(200, 200, 200),
                               outline=(80, 80, 80))
        draw.rectangle([x, y + h - 12, x + w, y + h], fill=(190, 160, 110))
        draw.polygon([(x + 6, y + h - 12), (x + 30, y + h - 22), (x + 56, y + h - 12)], fill=(170, 140, 95))
    elif key == "bern":
        draw.rectangle([x, y + h - 14, x + w, y + h], fill=(120, 150, 110))
        building(draw, x + 6, y + h - 44, w - 12, 30, col=(235, 230, 215), roof=(60, 90, 60))
        draw.rectangle([x + w - 26, y + 6, x + w - 6, y + 26], fill=(200, 30, 30))
        draw.rectangle([x + w - 22, y + 12, x + w - 10, y + 20], fill=(255, 255, 255))
        draw.rectangle([x + w - 18, y + 8, x + w - 14, y + 24], fill=(255, 255, 255))
        # ballot box
        draw.rectangle([x + 8, y + 8, x + 30, y + 24], fill=(240, 240, 240), outline=(80, 80, 80))
        draw.rectangle([x + 14, y + 4, x + 24, y + 10], fill=(255, 255, 255), outline=(80, 80, 80))
    elif key == "jerusalem":
        draw.rectangle([x, y + h - 12, x + w, y + h], fill=(200, 185, 150))
        dome(draw, x + w * 0.3, y + 6, w * 0.4, h - 18)
        draw.rectangle([x + 4, y + h - 26, x + w - 4, y + h - 12], fill=(225, 215, 190),
                       outline=(150, 140, 115))
        for i in range(5):
            draw.line([(x + 10 + i * (w - 20) / 4, y + h - 26),
                       (x + 10 + i * (w - 20) / 4, y + h - 12)], fill=(150, 140, 115))
        sun(draw, x + w - 14, y + 12, 9)
    elif key == "kohlu":
        draw.polygon([(x, y + h), (x + w * 0.3, y + 10), (x + w * 0.6, y + h)], fill=(120, 110, 95))
        draw.polygon([(x + w * 0.4, y + h), (x + w * 0.7, y + 4), (x + w, y + h)], fill=(90, 85, 75))
        draw.polygon([(x + w * 0.3 - 8, y + 10), (x + w * 0.3, y + 2), (x + w * 0.3 + 8, y + 10)],
                     fill=(255, 255, 255))
        draw.rectangle([x, y + h - 12, x + w, y + h], fill=(70, 60, 50))
        # two trucks
        for tx in (x + 8, x + w // 2 + 4):
            draw.rectangle([tx, y + h - 26, tx + 26, y + h - 14], fill=(180, 60, 40))
            draw.rectangle([tx + 26, y + h - 22, tx + 36, y + h - 14], fill=(60, 60, 60))
            draw.ellipse([tx + 4, y + h - 15, tx + 10, y + h - 9], fill=(20, 20, 20))
            draw.ellipse([tx + 26, y + h - 15, tx + 32, y + h - 9], fill=(20, 20, 20))
    elif key == "sudan":
        draw.rectangle([x, y + h - 14, x + w, y + h], fill=(210, 180, 130))
        sun(draw, x + w - 16, y + 12, 11, col=(250, 170, 60))
        # drone silhouette
        dx, dy = x + w / 2, y + 16
        draw.ellipse([dx - 12, dy - 3, dx + 12, dy + 3], fill=(40, 40, 40))
        draw.ellipse([dx - 20, dy - 5, dx - 8, dy - 1], outline=(40, 40, 40), width=1)
        draw.ellipse([dx + 8, dy - 5, dx + 20, dy - 1], outline=(40, 40, 40), width=1)
        draw.line([(dx, dy + 3), (dx, dy + 10)], fill=(40, 40, 40), width=1)
        # car + small building
        draw.rectangle([x + 8, y + h - 26, x + 44, y + h - 14], fill=(60, 90, 140))
        draw.polygon([(x + 12, y + h - 32), (x + 20, y + h - 26), (x + 36, y + h - 26),
                      (x + 40, y + h - 32)], fill=(60, 90, 140))
        draw.rectangle([x + w - 34, y + h - 30, x + w - 8, y + h - 14], fill=(200, 190, 170),
                       outline=(120, 110, 90))
    elif key == "bangladesh":
        draw.rectangle([x, y + h - 12, x + w, y + h], fill=(110, 110, 110))
        draw.rectangle([x + 6, y + h - 30, x + w - 6, y + h - 12], fill=(200, 170, 60))
        for i in range(6):
            draw.line([(x + 10 + i * (w - 20) / 5, y + h - 30),
                       (x + 10 + i * (w - 20) / 5, y + h - 12)], fill=(120, 90, 20), width=2)
        for i in range(5):
            px = x + 12 + i * (w - 24) / 4
            draw.ellipse([px - 3, y + 12, px + 3, y + 18], fill=(40, 40, 40))
            draw.rectangle([px - 4, y + 18, px + 4, y + 30], fill=(30, 80, 160))
    elif key == "italy":
        draw.rectangle([x, y + h - 12, x + w, y + h], fill=(60, 140, 90))
        draw.rectangle([x + 6, y + 8, x + w - 6, y + h - 12], fill=(40, 110, 170), outline=(255, 255, 255))
        draw.line([(x + 6, y + h // 2), (x + w - 6, y + h // 2)], fill=(255, 255, 255), width=1)
        draw.line([(x + w // 2, y + 8), (x + w // 2, y + h - 12)], fill=(255, 255, 255), width=1)
        # trophy
        draw.polygon([(x + w / 2 - 8, y + 12), (x + w / 2 + 8, y + 12), (x + w / 2 + 5, y + 26),
                      (x + w / 2 - 5, y + 26)], fill=GOLD)
        draw.rectangle([x + w / 2 - 6, y + 26, x + w / 2 + 6, y + 30], fill=GOLD)
        draw.ellipse([x + w - 18, y + h - 24, x + w - 8, y + h - 14], fill=(220, 220, 60),
                     outline=(255, 255, 255))
    elif key == "ecuador":
        draw.polygon([(x, y + h), (x + w * 0.35, y + 8), (x + w * 0.7, y + h)], fill=(90, 130, 90))
        draw.polygon([(x + w * 0.55, y + h), (x + w * 0.85, y + 2), (x + w, y + h)], fill=(70, 110, 80))
        draw.polygon([(x + w * 0.35 - 8, y + 8), (x + w * 0.35, y), (x + w * 0.35 + 8, y + 8)],
                     fill=(255, 255, 255))
        draw.rectangle([x + 8, y + h - 22, x + 34, y + h - 8], fill=(240, 240, 240), outline=(80, 80, 80))
        draw.rectangle([x + 14, y + h - 28, x + 28, y + h - 22], fill=(255, 255, 255),
                       outline=(80, 80, 80))
        draw.rectangle([x + w - 26, y + 6, x + w - 8, y + 20], fill=(250, 204, 72))
        draw.rectangle([x + w - 26, y + 11, x + w - 8, y + 15], fill=BLUE)
        draw.rectangle([x + w - 26, y + 15, x + w - 8, y + 20], fill=(200, 40, 40))
    elif key == "cygnus":
        scene_sky(draw, x, y, w, h, (20, 30, 60), (70, 90, 140))
        for (sx, sy) in [(x + 10, y + 8), (x + w - 12, y + 10), (x + w * 0.55, y + 5)]:
            draw.ellipse([sx - 1, sy - 1, sx + 1, sy + 1], fill=(255, 255, 255))
        rocket(draw, x + w / 2 - 7, y + h - 22, 26)
        draw.rectangle([x, y + h - 8, x + w, y + h], fill=(90, 100, 90))
        # ISS hint
        draw.rectangle([x + 6, y + 8, x + 34, y + 14], fill=(180, 180, 200), outline=(100, 100, 120))
        draw.rectangle([x + 12, y + 10, x + 28, y + 12], fill=(60, 60, 120))
    else:
        draw.rectangle([x, y, x + w, y + h], fill=(220, 220, 220))

CARDS = [
    dict(n=1, key="spain", place="Madrid", region="Europe", tag="ELECTION", badge="OFFICIAL",
         head="Spain's right wins 186 of 350 seats; Sánchez concedes",
         body="PP 132 + UPN 2 · Vox 52 · Others 48 · PSOE 116. PP + UPN + Vox = 186 of 350, majority 176. WHY IT MATTERS: Ends Sánchez's 8 years in power; Congress meets 23 Dec. 19:00 UTC polls close.",
         src="Interior Ministry · RTÉ · CNN · France 24",
         call="Reports: turnout over 79%, highest since 1982"),
    dict(n=2, key="hormuz", place="Strait of Hormuz", region="Middle East", tag="CONFLICT", badge="CLAIM",
         head="Iran's Guards say 3 tankers hit mines in Hormuz",
         body="Not verified: US says main lanes are clear. Sun 29 Nov.",
         src="Tasnim · Al Jazeera · CENTCOM", call="3 TANKERS, IRAN SAYS"),
    dict(n=3, key="kyiv", place="Kyiv", region="Eastern Europe", tag="DIPLOMACY", badge="CONFIRMED",
         head="Zelensky offers a ceasefire on the current front line",
         body="“A very careful compromise,” he says. About 08:00 UTC report.",
         src="Al Jazeera · Kyiv Post", call="CEASEFIRE OFFER"),
    dict(n=4, key="shenzhou", place="Inner Mongolia", region="Asia-Pacific", tag="SPACE", badge="OFFICIAL",
         head="Shenzhou-23 lands with Pakistan's first astronaut",
         body="189 days in orbit for two of the three crew. 21:21 UTC landing.",
         src="Xinhua · CMSA · RTHK", call="LANDED 21:21 UTC"),
    dict(n=5, key="bern", place="Bern", region="Europe", tag="REFERENDUM", badge="OFFICIAL",
         head="Swiss voters ease limits on arms exports",
         body="54.3% yes in the national referendum. 11:00 UTC polls close.",
         src="swissinfo · AFP", call="54.3% YES"),
    dict(n=6, key="jerusalem", place="Jerusalem", region="Middle East", tag="SECURITY", badge="OFFICIAL",
         head="Israel backs pilot deployment of Gaza stabilisation force",
         body="Its task: disarm Hamas. Ben-Gvir votes no. Sun 29 Nov.",
         src="France 24 · CNBC · Arab News", call="PILOT APPROVED"),
    dict(n=7, key="kohlu", place="Kohlu, Pakistan", region="South Asia", tag="ATTACK", badge="CONFIRMED",
         head="Gunmen kill 11 coal miners in Balochistan",
         body="11 dead, taken from two trucks, police say. Sun 29 Nov.",
         src="Reuters · Dawn · Arab News", call="11 MINERS KILLED"),
    dict(n=8, key="sudan", place="West Kordofan, Sudan", region="Africa", tag="CONFLICT", badge="REPORTED",
         head="Drone strikes kill 14 civilians in Sudan",
         body="14 dead: 8 in a car, 6 in a restaurant. Sun 29 Nov.",
         src="AFP · Sudan Tribune", call="14 KILLED"),
    dict(n=9, key="crete", place="Crete, Greece", region="Europe", tag="MIGRATION", badge="OFFICIAL",
         head="Crete sees 2,027 migrant arrivals in one day",
         body="2,027 in 24 h, most this year, minister says. Sun 29 Nov.",
         src="Kathimerini · AA · Greek Herald", call="2,027 ARRIVALS"),
    dict(n=10, key="bangladesh", place="Shariatpur, Bangladesh", region="South Asia", tag="UNREST", badge="CONFIRMED",
         head="Lockdown clashes kill 2 in Bangladesh",
         body="2 dead as Awami League lockdown begins. Sun 29 Nov.",
         src="Dhaka Tribune · TBS · ANI", call="2 KILLED"),
    dict(n=11, key="italy", place="Bologna, Italy", region="Europe", tag="SPORT", badge="OFFICIAL",
         head="Italy beat Spain to win a 4th straight Davis Cup",
         body="Italy 2-1 Spain, their 4th title in a row. About 22:00 UTC title won.",
         src="ITF · Tennis Majors", call="ITALY 2-1 SPAIN"),
    dict(n=12, key="ecuador", place="Quito, Ecuador", region="Latin America", tag="ELECTION", badge="CONFIRMED",
         head="Ecuador votes early for mayors; Quito mayor Muñoz leads",
         body="39.9% for Muñoz; 79% of tallies counted. 22:00 UTC polls close.",
         src="Primicias · Vistazo · Extra", call="PARTIAL COUNT"),
    dict(n=13, key="cygnus", place="Cape Canaveral, USA", region="North America", tag="SPACE", badge="OFFICIAL",
         head="SpaceX launches Cygnus XL cargo ship to the ISS",
         body="About 11,000 lb of cargo; due at ISS 1 Dec. 15:47 UTC launch.",
         src="NASA · SpaceX · Space.com", call="LAUNCHED 15:47 UTC"),
]

ALSO = [
    (14, "Kyiv: 101 of 140 Russian drones downed", "Air Force"),
    (15, "Ukraine: Russian strikes kill at least 3", "AP"),
    (16, "Moscow: says it downed 1,017 drones — CLAIM", "MoD"),
    (17, "Russia: drones hit a rubber factory", "Kyiv Independent"),
    (18, "Albania: second day of street clashes", "Euronews"),
    (19, "Moldova: Gagauzia elects a governor", "Moldova 1"),
    (20, "Vatican: Pope Leo XIV opens Advent", "Vatican News"),
    (21, "Football: Arsenal 2-2 Man City", "Premier League"),
    (22, "Rugby: France beat South Africa 40-34", "AP"),
    (23, "MotoGP: Fernandez wins in Valencia", "MotoGP"),
    (24, "Chess: Sindarov leads Gukesh 3-2 in Geneva", "FIDE"),
    (25, "Israel: Netanyahu-Eisenkot talks fail", "Reuters"),
    (26, "Riyadh: says it downed 3 missiles — CLAIM", "Coalition"),
    (27, "Pakistan: to send troops to Saudi Arabia", "AP"),
    (28, "Gulf: US says it hit Iran mine boat — CLAIM", "CENTCOM"),
    (29, "Iran: says US drone hit a fishing boat — CLAIM", "Xinhua"),
    (30, "Jordan: church attack toll rises to 10", "Petra"),
    (31, "OPEC+: puts off 2027 quotas until June", "OPEC"),
    (32, "Formula 1: Antonelli wins Qatar Grand Prix", "F1"),
    (33, "Kazakhstan: council elections, 58.6% turnout", "CEC"),
    (34, "Libya: recalls its ambassador to Ukraine", "AA"),
    (35, "Algeria: FLN leads local election results", "ANIE"),
    (36, "DR Congo: Ebola deaths pass 6,000", "AFP"),
    (37, "Karachi: building collapse toll rises to 16", "Dawn"),
    (38, "India: highway crash kills 13 pilgrims", "Police"),
    (39, "Seoul: Kim-Xi summit not confirmed", "Korea Times"),
    (40, "China: rocket puts 4 satellites in orbit", "Xinhua"),
    (41, "Cricket: NZ lead India by 243 runs", "Cricinfo"),
    (42, "United States: storms delay over 5,000 flights", "AP"),
    (43, "Skiing: Shiffrin's 100th slalom podium", "AP"),
]

PILLS = [("Europe", 11), ("Middle East", 9), ("Eastern Europe", 5), ("South Asia", 4),
         ("Africa", 4), ("North America", 3), ("East Asia", 2), ("Asia-Pacific", 1),
         ("Latin America", 1), ("Central Asia", 1), ("Global", 1), ("Oceania", 1)]

KPI = [("186", "SEATS · SPAIN RIGHT"), ("3", "TANKERS · HORMUZ"),
       ("1,246", "DRONES CLAIMED"), ("2,027", "ARRIVALS · CRETE"),
       ("54.3%", "SWISS YES"), ("6,000", "EBOLA DEATHS")]

UTC = [("08:00", "Zelensky ceasefire offer"), ("11:00", "Swiss polls shut"),
       ("15:47", "Cygnus launch"), ("19:00", "Spain polls shut"),
       ("21:21", "Shenzhou lands"), ("22:00", "Italy win Davis Cup")]

MAP_PINS = [(1, "Madrid", 0.44, 0.30), (2, "Hormuz", 0.63, 0.42),
            (3, "Kyiv", 0.56, 0.23), (4, "Inner Mongolia", 0.80, 0.28),
            (5, "Bern", 0.475, 0.29), (6, "Jerusalem", 0.595, 0.395),
            (7, "Kohlu", 0.70, 0.40), (8, "West Kordofan", 0.55, 0.55),
            (9, "Crete", 0.525, 0.355), (10, "Shariatpur", 0.74, 0.44),
            (11, "Bologna", 0.51, 0.325), (12, "Quito", 0.26, 0.56),
            (13, "Cape Canaveral", 0.21, 0.37)]

def num_disc(draw, x, y, n, r=9):
    draw.ellipse([x - r, y - r, x + r, y + r], fill=NAVY, outline=(255, 255, 255), width=1)
    t = str(n)
    f = font(11 if len(t) < 2 else 9, bold=True)
    draw.text((x - draw.textlength(t, font=f) / 2, y - f.size / 2 - 1), t, font=f, fill=(255, 255, 255))


def draw_card(draw, c, x, y, w, h, hero=False):
    draw.rectangle([x, y, x + w, y + h], fill=(255, 255, 255), outline=(190, 185, 175))
    sh = 78 if hero else 46
    draw_scene(draw, c["key"], x + 1, y + 1, w - 2, sh)
    num_disc(draw, x + 13, y + 13, c["n"])
    bf = font(9, bold=True)
    bw = int(draw.textlength(c["badge"], font=bf)) + 10
    draw.rectangle([x + w - bw - 5, y + 5, x + w - 5, y + 5 + 15], fill=badge_color(c["badge"]))
    draw.text((x + w - bw, y + 6), c["badge"], font=bf, fill=(255, 255, 255))
    # callout chip at bottom-left of scene
    if c.get("call"):
        cf = font(8, bold=True)
        cw = int(draw.textlength(c["call"], font=cf)) + 8
        draw.rectangle([x + 4, y + sh - 15, x + 4 + cw, y + sh - 2], fill=(20, 20, 20))
        draw.text((x + 8, y + sh - 14), c["call"], font=cf, fill=(255, 255, 255))
    ty = y + sh + 5
    wide_hero = hero and w > 300
    pf = font(9, bold=True)
    tag_w = draw.textlength(c["tag"], font=pf)
    place_txt = (c["place"] + " · " + c["region"]).upper() if wide_hero else c["place"].upper()
    avail = w - 12 - tag_w - 8
    while draw.textlength(place_txt, font=pf) > avail and len(place_txt) > 4:
        place_txt = place_txt[:-2]
    draw.text((x + 6, ty), place_txt, font=pf, fill=RED)
    draw.text((x + w - tag_w - 6, ty), c["tag"], font=pf, fill=GREY)
    ty += 13
    hf = font(19 if wide_hero else 15 if hero else 11, bold=True)
    hlead = 22 if wide_hero else 18 if hero else 13
    ty = text_block(draw, x + 6, ty, c["head"], hf, w - 12,
                    leading=hlead, max_lines=3)
    ty += 2
    bf2 = font(11 if wide_hero else 10 if hero else 8)
    blead = 13 if wide_hero else 12 if hero else 10
    room = (y + h - 16) - ty
    maxb = max(1, room // blead)
    text_block(draw, x + 6, ty, c["body"], bf2, w - 12,
               leading=blead, max_lines=maxb)
    sf = font(9 if hero else 7)
    draw.text((x + 6, y + h - 12), c["src"], font=sf, fill=GREY)


def draw_map(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(214, 232, 240), outline=(190, 185, 175))
    land = (222, 205, 165)
    # rough continents
    draw.polygon([(x + w * 0.04, y + h * 0.30), (x + w * 0.12, y + h * 0.12),
                  (x + w * 0.28, y + h * 0.18), (x + w * 0.30, y + h * 0.38),
                  (x + w * 0.20, y + h * 0.48), (x + w * 0.08, y + h * 0.44)], fill=land)
    draw.polygon([(x + w * 0.26, y + h * 0.55), (x + w * 0.34, y + h * 0.52),
                  (x + w * 0.38, y + h * 0.68), (x + w * 0.32, y + h * 0.88),
                  (x + w * 0.27, y + h * 0.78)], fill=land)
    draw.polygon([(x + w * 0.46, y + h * 0.18), (x + w * 0.54, y + h * 0.12),
                  (x + w * 0.58, y + h * 0.26), (x + w * 0.52, y + h * 0.34),
                  (x + w * 0.46, y + h * 0.30)], fill=land)
    draw.polygon([(x + w * 0.48, y + h * 0.40), (x + w * 0.58, y + h * 0.36),
                  (x + w * 0.62, y + h * 0.52), (x + w * 0.56, y + h * 0.72),
                  (x + w * 0.50, y + h * 0.60)], fill=land)
    draw.polygon([(x + w * 0.60, y + h * 0.14), (x + w * 0.78, y + h * 0.10),
                  (x + w * 0.94, y + h * 0.22), (x + w * 0.90, y + h * 0.44),
                  (x + w * 0.74, y + h * 0.50), (x + w * 0.62, y + h * 0.36)], fill=land)
    draw.ellipse([x + w * 0.80, y + h * 0.62, x + w * 0.92, y + h * 0.78], fill=land)
    for (n, name, fx, fy) in MAP_PINS:
        px, py = x + w * fx, y + h * fy
        draw.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED, outline=(255, 255, 255), width=1)
        t = str(n)
        f = font(7, bold=True)
        draw.text((px - draw.textlength(t, font=f) / 2, py - 4), t, font=f, fill=(255, 255, 255))


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # utility bar
    d.rectangle([0, 0, W, 20], fill=NAVY)
    uf = font(11, bold=True)
    ut = "43 STORIES  ·  12 REGIONS  ·  13 DRAWN SCENES  —  ALL HAPPENED OR FIRST REPORTED SUN 29 NOV 2026"
    d.text(((W - d.textlength(ut, font=uf)) / 2, 4), ut, font=uf, fill=(255, 255, 255))
    # masthead
    tf = font(46, bold=True, serif=True)
    title = "Sunday 29 November 2026"
    d.text(((W - d.textlength(title, font=tf)) / 2, 22), title, font=tf, fill=NAVY)
    sf = font(15, italic=True, serif=True)
    sub = "Spain swings right · Iran claims 3 tankers hit in Hormuz · Zelensky offers a front-line ceasefire"
    d.text(((W - d.textlength(sub, font=sf)) / 2, 74), sub, font=sf, fill=(120, 40, 30))
    # region pills
    pf = font(9, bold=True)
    px = 8
    for (name, cnt) in PILLS:
        label = name + " " + str(cnt)
        wpx = int(d.textlength(label, font=pf)) + 12
        d.rounded_rectangle([px, 96, px + wpx, 116], 9, fill=NAVY2 if cnt >= 5 else (225, 222, 212),
                            outline=NAVY2)
        d.text((px + 6, 101), label, font=pf,
               fill=(255, 255, 255) if cnt >= 5 else NAVY)
        px += wpx + 5
    # KPI strip navy
    d.rectangle([0, 122, W, 170], fill=NAVY)
    cw = W / 6
    for i, (num, lab) in enumerate(KPI):
        cx = i * cw
        if i:
            d.line([(cx, 128), (cx, 164)], fill=(90, 120, 160), width=1)
        nf = font(26, bold=True)
        d.text((cx + (cw - d.textlength(num, font=nf)) / 2, 126), num, font=nf, fill=(255, 255, 255))
        lf = font(9, bold=True)
        d.text((cx + (cw - d.textlength(lab, font=lf)) / 2, 154), lab, font=lf, fill=(170, 200, 230))
    # UTC strip
    d.rectangle([0, 174, W, 192], fill=(232, 230, 222))
    uf2 = font(10, bold=True)
    parts = ["SUNDAY IN UTC"]
    for (t, what) in UTC:
        parts.append(t + " " + what)
    line = "   ·   ".join(parts)
    # draw with red times: simple single line, times in red via segments
    x = 8
    d.text((x, 178), "SUNDAY IN UTC", font=uf2, fill=NAVY)
    x += d.textlength("SUNDAY IN UTC", font=uf2) + 8
    rf = font(10, bold=True)
    bf3 = font(10)
    for (t, what) in UTC:
        d.text((x, 178), t, font=rf, fill=RED)
        x += d.textlength(t, font=rf) + 4
        d.text((x, 178), what, font=bf3, fill=INK)
        x += d.textlength(what, font=bf3) + 4
        d.text((x, 178), "·", font=bf3, fill=GREY)
        x += d.textlength("·", font=bf3) + 8
    # hero row: Spain wide + Hormuz + Crete
    draw_card(d, CARDS[0], 8, 196, 500, 190, hero=True)
    draw_card(d, CARDS[1], 514, 196, 244, 190, hero=True)
    draw_card(d, CARDS[8], 764, 196, 252, 190, hero=True)
    # cards 4-13: two rows of 5
    row1 = [CARDS[2], CARDS[3], CARDS[4], CARDS[5], CARDS[6]]
    row2 = [CARDS[7], CARDS[9], CARDS[10], CARDS[11], CARDS[12]]
    for r, cards in enumerate((row1, row2)):
        y = 390 + r * 148
        for i, c in enumerate(cards):
            draw_card(d, c, 8 + i * 202, y, 196, 144)
    # ALSO list
    hf = font(12, bold=True)
    d.text((8, 686), "ALSO ON SUNDAY 29 NOVEMBER", font=hf, fill=NAVY)
    d.text((8 + d.textlength("ALSO ON SUNDAY 29 NOVEMBER", font=hf) + 8, 688),
           "30 more stories, each with its source", font=font(10, italic=True), fill=GREY)
    d.line([(8, 702), (W - 8, 702)], fill=NAVY, width=1)
    af = font(9)
    afb = font(9, bold=True)
    for col in range(2):
        cx = 8 + col * 504
        for j in range(15):
            n, head, src = ALSO[col * 15 + j]
            y = 706 + j * 9 + (j // 5) * 0
            d.text((cx, y), str(n), font=afb, fill=RED)
            d.text((cx + 20, y), head + "  (" + src + ")", font=af, fill=INK)
    # bottom: DATE CHECK left, map right
    d.rectangle([8, 850, 568, 972], outline=RED, width=2)
    d.rectangle([8, 850, 108, 868], fill=RED)
    d.text((12, 852), "DATE CHECK", font=font(10, bold=True), fill=(255, 255, 255))
    df = font(10)
    y = text_block(d, 16, 874, "Not Sunday's news — Sat 28: Taiwan local elections · Victoria votes · "
                   "Kunar blast · Myanmar air strikes · LA quake · Libertadores final · Falklands ruling.",
                   df, 540, leading=13, max_lines=3)
    y += 4
    text_block(d, 16, y, "Not yet happened — Mon 30: Duterte ICC trial opens.",
               df, 540, leading=13, max_lines=2)
    d.text((576, 850), "WHERE IT HAPPENED", font=font(11, bold=True), fill=NAVY)
    d.text((576 + d.textlength("WHERE IT HAPPENED", font=font(11, bold=True)) + 6, 852),
           "pins = picture numbers", font=font(9, italic=True), fill=GREY)
    draw_map(d, 576, 866, 440, 72)
    lf2 = font(8)
    leg1 = "  ·  ".join("%d %s" % (n, nm) for (n, nm, _, _) in MAP_PINS[:7])
    leg2 = "  ·  ".join("%d %s" % (n, nm) for (n, nm, _, _) in MAP_PINS[7:])
    d.text((576, 942), leg1, font=lf2, fill=INK)
    d.text((576, 954), leg2, font=lf2, fill=INK)
    # footer HOW SURE
    fy = 980
    d.text((8, fy), "HOW SURE", font=font(10, bold=True), fill=NAVY)
    x = 8 + d.textlength("HOW SURE", font=font(10, bold=True)) + 10
    ff = font(9)
    for (lab, desc) in [("OFFICIAL", "an authority's word"), ("CONFIRMED", "2+ outlets"),
                        ("REPORTED", "witnesses or one outlet"), ("CLAIM", "one side, unverified")]:
        wch = chip(d, x, fy, lab, font(9, bold=True), badge_color(lab))
        x += wch + 4
        d.text((x, fy + 1), desc, font=ff, fill=GREY)
        x += d.textlength(desc, font=ff) + 14
    d.text(((W - d.textlength("Times are UTC.  “Sun 29 Nov” = hour not reported  ·  all scenes are drawn.",
                              font=font(9))) / 2, 1000),
           "Times are UTC.  “Sun 29 Nov” = hour not reported  ·  all scenes are drawn.",
           font=font(9), fill=GREY)
    return img


def main():
    img = render()
    out = os.path.join(BASE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, img.size)


if __name__ == "__main__":
    main()
