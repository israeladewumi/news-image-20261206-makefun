"""Build the Sunday 6 December 2026 front page as a 1024x1024 PNG.

Four generated editorial illustrations carry the lead and three panels;
the fifth story uses a small drawn graphic. Captions are typeset with
Pillow over a paper-coloured page so every word stays crisp.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ART_DIR = os.path.join(HERE, "art")

GAZA_ART = os.path.join(
    ART_DIR, "media-generation-gaza-panel-0-30036066-be2d-4a7f-abfc-16ce430df50e.webp")
CAPITOL_ART = os.path.join(
    ART_DIR, "media-generation-capitol-panel-0-665306d7-4786-4913-a3bb-e828b1250698.webp")
GAMBIA_ART = os.path.join(
    ART_DIR, "media-generation-gambia-panel-0-c051a7c1-709b-4443-b858-a9e6f1cc881d.webp")
HORMUZ_ART = os.path.join(
    ART_DIR, "media-generation-hormuz-panel-0-af233be5-8563-49ea-ae9a-a4075a3d1c8f.webp")

SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

PAPER = (248, 243, 232)
INK = (22, 22, 27)
ACCENT = (176, 32, 32)
NAVY = (17, 37, 74)
MUTED = (82, 82, 87)
COPPER = (156, 92, 44)
SAND = (214, 196, 160)

PAGE = 1024
MARGIN = 28

canvas = Image.new("RGB", (PAGE, PAGE), PAPER)
pen = ImageDraw.Draw(canvas)


def typeface(path, size):
    return ImageFont.truetype(path, size)


def cropped(path, box_w, box_h, focus_x=0.5, focus_y=0.5):
    """Scale an illustration to cover its box, then crop around a focus."""
    pic = Image.open(path).convert("RGB")
    scale = max(box_w / pic.width, box_h / pic.height)
    big = pic.resize((round(pic.width * scale), round(pic.height * scale)),
                     Image.LANCZOS)
    left = round((big.width - box_w) * focus_x)
    top = round((big.height - box_h) * focus_y)
    return big.crop((left, top, left + box_w, top + box_h))


def wrapped(text, fnt, max_w):
    lines = []
    current = ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if pen.textlength(trial, font=fnt) <= max_w:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def tag_chip(x, y, label):
    fnt = typeface(SANS_BOLD, 17)
    width = pen.textlength(label, font=fnt) + 16
    pen.rectangle([x, y, x + width, y + 26], fill=ACCENT)
    pen.text((x + 8, y + 3), label, font=fnt, fill=(255, 255, 255))
    return y + 32


def story_block(x, y, width, art_h, art, headline, caption,
                focus_x=0.5, focus_y=0.5, head_size=32, cap_size=19,
                label=None):
    """Draw one story: picture, section chip, headline, caption."""
    if art is not None:
        canvas.paste(cropped(art, width, art_h, focus_x, focus_y), (x, y))
        pen.rectangle([x, y, x + width - 1, y + art_h - 1],
                      outline=INK, width=2)
    cursor = y + art_h + 8
    if label:
        cursor = tag_chip(x, cursor, label)
    head_font = typeface(SERIF_BOLD, head_size)
    for line in wrapped(headline, head_font, width):
        pen.text((x, cursor), line, font=head_font, fill=INK)
        cursor += head_size + 4
    cap_font = typeface(SANS_REG, cap_size)
    for line in wrapped(caption, cap_font, width):
        pen.text((x, cursor), line, font=cap_font, fill=MUTED)
        cursor += cap_size + 5
    return cursor


def masthead():
    pen.text((MARGIN, 12), "THE WORLD IN A DAY",
             font=typeface(SERIF_BOLD, 48), fill=INK)
    pen.text((MARGIN, 68), "SUNDAY  ·  6 DECEMBER 2026",
             font=typeface(SANS_BOLD, 27), fill=ACCENT)
    side = "ONE IMAGE · FIVE STORIES"
    side_font = typeface(SANS_BOLD, 19)
    pen.text((PAGE - MARGIN - pen.textlength(side, font=side_font), 72),
             side, font=side_font, fill=MUTED)
    pen.line([MARGIN, 104, PAGE - MARGIN, 104], fill=INK, width=4)
    pen.line([MARGIN, 110, PAGE - MARGIN, 110], fill=INK, width=1)


def mine_graphic(x, y, width, height):
    """Drawn panel for the Reko Diq story: desert hills, a mine
    headframe and a halted haul road under a copper sun."""
    pen.rectangle([x, y, x + width, y + height], fill=(240, 233, 216),
                  outline=INK, width=2)
    horizon = y + height - 26
    sun_x, sun_y = x + width - 52, y + 30
    pen.ellipse([sun_x - 17, sun_y - 17, sun_x + 17, sun_y + 17],
                fill=COPPER)
    pen.polygon([(x + 8, horizon), (x + 84, y + 34), (x + 150, horizon)],
                fill=SAND, outline=INK)
    pen.polygon([(x + 96, horizon), (x + 176, y + 22), (x + 248, horizon)],
                fill=(196, 172, 128), outline=INK)
    frame_x = x + 118
    pen.line([frame_x, horizon, frame_x + 22, y + 40], fill=INK, width=4)
    pen.line([frame_x + 44, horizon, frame_x + 22, y + 40], fill=INK, width=4)
    pen.line([frame_x + 6, y + 66, frame_x + 38, y + 66], fill=INK, width=3)
    pen.ellipse([frame_x + 14, y + 32, frame_x + 30, y + 48], fill=NAVY)
    pen.line([x + 10, horizon + 8, x + width - 10, horizon + 8],
             fill=INK, width=3)
    for step in range(6):
        dash_x = x + 18 + step * 42
        pen.line([dash_x, horizon + 15, dash_x + 22, horizon + 15],
                 fill=COPPER, width=3)
    bar_y = y + 52
    pen.rectangle([x + width - 132, bar_y, x + width - 10, bar_y + 22],
                  fill=ACCENT)
    halt_font = typeface(SANS_BOLD, 15)
    halt_text = "WORK HALTED"
    halt_w = pen.textlength(halt_text, font=halt_font)
    pen.text((x + width - 10 - halt_w - 6, bar_y + 3), halt_text,
             font=halt_font, fill=(255, 255, 255))


def ticker_block(y):
    pen.line([MARGIN, y, PAGE - MARGIN, y], fill=INK, width=2)
    text = ("ALSO TODAY:  Eisenkot races a midnight deadline to form an "
            "Israeli government  ·  Russian strikes target Ukraine's "
            "Kaniv dam  ·  Fort Hood families speak after the first US "
            "military execution since 1961")
    fnt = typeface(SANS_BOLD, 17)
    cursor = y + 8
    for line in wrapped(text, fnt, PAGE - 2 * MARGIN):
        pen.text((MARGIN, cursor), line, font=fnt, fill=NAVY)
        cursor += 22
    return cursor


def build_page():
    masthead()
    full_w = PAGE - 2 * MARGIN
    lead_end = story_block(
        MARGIN, 120, full_w, 140, GAZA_ART,
        "ISRAEL KILLS HAMAS MILITARY CHIEF IN GAZA",
        "An overnight strike in Gaza City kills Nafez Sabih, the fifth "
        "Qassam Brigades commander killed since the war began in "
        "October 2023, Israel and Hamas say.",
        focus_x=0.62, focus_y=0.45, head_size=34, cap_size=20,
        label="LEAD STORY")

    col_w = (full_w - 18) // 2
    row_y = lead_end + 4
    left_end = story_block(
        MARGIN, row_y, col_w, 96, CAPITOL_ART,
        "SCHUMER TO RETIRE IN 2028",
        "\"It's time to pass the torch,\" the Senate Democratic leader "
        "says, ending nearly 50 years in Congress days after winning "
        "re-election as leader.",
        focus_x=0.5, focus_y=0.42, head_size=27, cap_size=18,
        label="UNITED STATES")
    right_end = story_block(
        MARGIN + col_w + 18, row_y, col_w, 96, GAMBIA_ART,
        "BARROW WINS THIRD TERM IN GAMBIA",
        "Provisional results give President Adama Barrow about 39% of "
        "the marble vote, ahead of Ousainou Darboe on about 34%.",
        focus_x=0.5, focus_y=0.38, head_size=27, cap_size=18,
        label="AFRICA")

    base_y = max(left_end, right_end) + 6
    wide_w = 590
    hormuz_end = story_block(
        MARGIN, base_y, wide_w, 84, HORMUZ_ART,
        "TANKERS BURN IN STRAIT OF HORMUZ",
        "Iran says five tankers exploded on an unauthorised route; "
        "maritime agencies report vessels hit off the UAE. Iran's "
        "account is unverified.",
        focus_x=0.42, focus_y=0.5, head_size=26, cap_size=18,
        label="ENERGY")

    mine_x = MARGIN + wide_w + 18
    mine_w = PAGE - MARGIN - mine_x
    mine_graphic(mine_x, base_y, mine_w, 84)
    cursor = tag_chip(mine_x, base_y + 92, "PAKISTAN")
    head_font = typeface(SERIF_BOLD, 26)
    for line in wrapped("MINE WORK HALTED AFTER ATTACK", head_font, mine_w):
        pen.text((mine_x, cursor), line, font=head_font, fill=INK)
        cursor += 30
    cap_font = typeface(SANS_REG, 18)
    mine_caption = ("Barrick suspends work at the Reko Diq copper-gold "
                    "project after militants killed eight hostages; "
                    "over 1,600 staff were rescued.")
    for line in wrapped(mine_caption, cap_font, mine_w):
        pen.text((mine_x, cursor), line, font=cap_font, fill=MUTED)
        cursor += 23

    end_y = ticker_block(max(hormuz_end, cursor) + 6)
    out_path = os.path.join(HERE, "entry.png")
    canvas.save(out_path, optimize=True)
    print("saved", out_path, os.path.getsize(out_path),
          "bytes; ticker ends at y =", end_y)


if __name__ == "__main__":
    build_page()
