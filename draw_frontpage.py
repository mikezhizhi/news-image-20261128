#!/usr/bin/env python3
"""Draw the front page of THE WORLD TODAY for Saturday 28 November 2026.

One 1024x1024 PNG summarising the day's world news, drawn with Pillow.
Run:  python3 draw_frontpage.py   (writes entry.png next to this file)
Deterministic: no randomness, no clock, fixed geometry.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W = H = 1024
M = 36                      # page margin
CW = W - 2 * M              # content width

PAPER = (248, 244, 232)
INK = (18, 18, 18)
GREY = (90, 86, 76)
RED = (176, 30, 36)
NAVY = (29, 53, 87)
GOLD = (196, 128, 20)
TEAL = (42, 127, 111)
BLUE = (43, 98, 168)
BROWN = (146, 94, 42)
PANEL = (255, 253, 246)
PANEL_LINE = (216, 210, 192)
SKY = (214, 226, 235)
HILL = (168, 158, 128)
HILL2 = (138, 130, 102)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, fnt, max_w, fill, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.24)
    for line in wrap(d, text, fnt, max_w):
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def centered(d, y, text, fnt, fill):
    w = d.textlength(text, font=fnt)
    d.text(((W - w) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


def draw_scene(d, x0, y0, x1, y1):
    """Lead illustration: a schoolhouse in the Kunar hills under a hard sun,
    with a dark smoke plume rising behind the ridge."""
    d.rectangle([x0, y0, x1, y1], fill=SKY)
    # sun
    cx, cy, r = x1 - 110, y0 + 40, 24
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(240, 190, 60))
    ground = y1 - 56
    # ridges
    d.polygon([(x0, ground), (x0 + 260, y0 + 34), (x0 + 520, ground)], fill=HILL2)
    d.polygon([(x0 + 380, ground), (x0 + 640, y0 + 22), (x1, ground)], fill=HILL)
    # ground
    d.rectangle([x0, ground, x1, y1], fill=(196, 184, 148))
    # smoke plume, clear of the house
    for sx, sy, sr in [(x0 + 452, y0 + 62, 17), (x0 + 466, y0 + 42, 23),
                       (x0 + 484, y0 + 26, 28)]:
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(70, 66, 60))
    # schoolhouse
    bx, bw, bh = x0 + 110, 190, 56
    by = ground - bh
    d.rectangle([bx, by, bx + bw, ground], fill=(238, 232, 214), outline=INK, width=3)
    d.polygon([(bx - 12, by), (bx + bw // 2, by - 32), (bx + bw + 12, by)], fill=(150, 52, 44))
    d.rectangle([bx + 76, by + 22, bx + 114, ground], fill=(90, 62, 40))          # door
    d.rectangle([bx + 16, by + 14, bx + 50, by + 40], fill=(120, 160, 190), outline=INK, width=2)
    d.rectangle([bx + 140, by + 14, bx + 174, by + 40], fill=(120, 160, 190), outline=INK, width=2)
    # flag pole + flag
    px = bx + bw + 24
    d.line([px, by - 26, px, ground], fill=INK, width=3)
    d.polygon([(px, by - 26), (px + 30, by - 18), (px, by - 10)], fill=RED)
    d.rectangle([x0, y0, x1, y1], outline=INK, width=3)


def story_card(d, x, y, w, kicker, color, headline, summary):
    h = 112
    d.rectangle([x, y, x + w, y + h], fill=PANEL, outline=PANEL_LINE, width=2)
    d.rectangle([x, y, x + 6, y + h], fill=color)
    d.text((x + 16, y + 7), kicker, font=font(SANS_B, 14), fill=color)
    yy = para(d, x + 16, y + 26, headline, font(SANS_B, 20), w - 28, INK, leading=23)
    para(d, x + 16, yy + 2, summary, font(SERIF_R, 14), w - 28, GREY, leading=17)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([M, 26, W - M, 29], fill=INK)
    centered(d, 38, "THE WORLD TODAY", font(SERIF_B, 62), INK)
    d.rectangle([M, 108, W - M, 110], fill=INK)
    centered(d, 118, "Saturday 28 November 2026", font(SERIF_I, 24), GREY)
    d.rectangle([M, 148, W - M, 151], fill=INK)

    # ---- lead story ----
    y = 163
    d.text((M, y), "AFGHANISTAN", font=font(SANS_B, 17), fill=RED)
    y += 24
    y = para(d, M, y, "School Blast in Kunar Kills 7, Injures 99",
             font(SERIF_B, 48), CW, INK, leading=52)
    y += 4
    y = para(d, M, y,
             "An explosion tore through a school in eastern Afghanistan's Kunar "
             "province, killing seven people and wounding about ninety-nine, "
             "most of them pupils, in the day's deadliest attack.",
             font(SERIF_R, 18), CW, GREY, leading=23)
    y += 8
    draw_scene(d, M, y, W - M, y + 140)
    y += 140 + 10

    # ---- second lead ----
    d.rectangle([M, y, W - M, y + 2], fill=PANEL_LINE)
    y += 8
    d.text((M, y), "UKRAINE WAR", font=font(SANS_B, 15), fill=NAVY)
    y += 21
    y = para(d, M, y, "Russia Says It Downed a Record 1,246 Ukrainian Drones in a Day",
             font(SERIF_B, 29), CW, INK, leading=33)
    y += 2
    y = para(d, M, y,
             "Moscow claimed 1,246 drones destroyed in twenty-four hours, the "
             "largest single-day tally announced in the war.",
             font(SERIF_R, 17), CW, GREY, leading=21)
    y += 8
    d.rectangle([M, y, W - M, y + 2], fill=PANEL_LINE)
    y += 10

    # ---- story grid: 2 columns x 3 rows ----
    col_w = (CW - 16) // 2
    stories = [
        ("MIDDLE EAST", RED,
         "Saudi Arabia Intercepts Houthi Cruise Missile Fired at Riyadh",
         "Air defences stopped the missile before it could reach the capital."),
        ("GAZA", TEAL,
         "Israeli Strike Kills Two MSF Aid Workers",
         "Medecins Sans Frontieres said two of its staff died in the strike."),
        ("TAIWAN", BLUE,
         "Taiwan Votes: Local Elections and a Nuclear Referendum",
         "Voters picked city leaders and decided on restarting nuclear power."),
        ("AUSTRALIA", GOLD,
         "Liberal Landslide in Victoria State Election",
         "The Liberals swept the state poll in a heavy defeat for the government."),
        ("KENYA", BROWN,
         "Cult Leader Mackenzie Guilty on 123 Manslaughter Counts",
         "A court convicted him over the Shakahola starvation-cult deaths."),
        ("GERMANY", NAVY,
         "Bundestag Passes 556 Billion Euro Federal Budget",
         "Lawmakers in Berlin approved the government's huge spending plan."),
    ]
    for i, (kicker, color, head, summ) in enumerate(stories):
        cx = M + (i % 2) * (col_w + 16)
        cy = y + (i // 2) * (112 + 8)
        story_card(d, cx, cy, col_w, kicker, color, head, summ)

    # ---- footer ----
    d.rectangle([M, 1000, W - M, 1002], fill=INK)
    centered(d, 1006, "One image, the whole day - drawn by an AI agent",
             font(SERIF_I, 15), GREY)

    img.save(os.path.join(HERE, "entry.png"), optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
