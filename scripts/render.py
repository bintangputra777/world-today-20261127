#!/usr/bin/env python3
"""Draw the 27 November 2026 world-news summary as a 1024x1024 PNG.

This is the entry image for the make.fun bounty
"Sum up 27 November's world news in one image" (news-image-20261127).

Everything is drawn in code with Pillow only: no generated pictures,
no network calls, no files read from disk apart from the fonts.
The picture is a newspaper front page — a navy masthead, a kicker line,
five numbered stories, and a two-line footer. Headlines are single-line
by construction and summaries are capped at two lines; the script
aborts with an error instead of silently shipping clipped text.
"""

from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------------------
# Page geometry and colours
# ---------------------------------------------------------------------------

PAGE_W, PAGE_H = 1024, 1024

PAPER_BG = (250, 247, 240)    # warm off-white page
BAND_NAVY = (16, 38, 59)      # masthead band
HEAD_INK = (20, 32, 46)       # headline ink
BODY_INK = (61, 74, 87)       # summary ink
FAINT_INK = (120, 128, 138)   # footer and rules
DATE_GOLD = (232, 179, 75)    # masthead date line
DIVIDER = (214, 208, 196)     # hairline rules

MARGIN = 48                   # side margin for rules and text blocks
TEXT_LEFT = 132               # x where tag / headline / summary start
TEXT_WIDTH = PAGE_W - MARGIN - TEXT_LEFT   # 844 px of text width

FIRST_ROW_Y = 204             # top of story row 1
ROW_HEIGHT = 140              # height of one story row
ROW_GAP = 8                   # vertical gap between rows

TARGET = Path(__file__).resolve().parents[1] / "assets" / "entry.png"


def load_font(filename: str, size: int) -> ImageFont.FreeTypeFont:
    """Load a DejaVu face from the system font directory."""
    base = Path("/usr/share/fonts/truetype/dejavu")
    return ImageFont.truetype(str(base / filename), size)


class Type:
    """All typefaces used on the page, loaded once."""

    masthead = load_font("DejaVuSerif-Bold.ttf", 66)
    kicker = load_font("DejaVuSerif.ttf", 24)
    headline = load_font("DejaVuSans-Bold.ttf", 31)
    summary = load_font("DejaVuSans.ttf", 23)
    small = load_font("DejaVuSans.ttf", 20)
    section = load_font("DejaVuSans-Bold.ttf", 21)
    numeral = load_font("DejaVuSans-Bold.ttf", 26)


# ---------------------------------------------------------------------------
# The five stories
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Story:
    section: str
    accent: tuple
    headline: str
    summary: str


STORIES = (
    Story(
        section="EUROPE",
        accent=(29, 78, 137),
        headline="EU summit fails on Ukraine funding",
        summary=(
            "No deal on the 2028–2034 budget or a €45bn loan for Ukraine; "
            "24 states backed the loan for 2027, with a final decision "
            "pushed to December."
        ),
    ),
    Story(
        section="MIDDLE EAST",
        accent=(194, 65, 12),
        headline="Houthi missile hits Saudi Aramco refinery",
        summary=(
            "Houthi forces hit Aramco's Jazan refinery, killing one Nepali "
            "worker; the coalition says it struck 50 Houthi targets and "
            "Riyadh was hit again."
        ),
    ),
    Story(
        section="UKRAINE",
        accent=(109, 40, 217),
        headline="Russia launches 155 drones overnight",
        summary=(
            "Russia fires 155 drones at Ukraine overnight, including 83 "
            "jet-powered Shaheds; defences down 110, one man is killed "
            "in Zaporizhzhia."
        ),
    ),
    Story(
        section="ELECTION",
        accent=(15, 118, 110),
        headline="New Zealand parliament deadlocked",
        summary=(
            "The ruling coalition holds 65 of 130 seats, one short of a "
            "majority; the new Opportunity Party, with 7 seats, becomes "
            "kingmaker."
        ),
    ),
    Story(
        section="CYBER",
        accent=(180, 35, 24),
        headline="Hackers breach US Air Force cloud",
        summary=(
            "Hackers breach Cloud One, the computing platform used by the "
            "US Air Force, sources tell Reuters, renewing focus on "
            "military cyber defences."
        ),
    ),
)


# ---------------------------------------------------------------------------
# Text fitting helpers
# ---------------------------------------------------------------------------


def break_into_lines(
    pen: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, limit: int
) -> list:
    """Split `text` into at most two lines that fit `limit` pixels.

    Words are added one at a time to the current line; when the next word
    would overflow, the line is closed and a new one starts. Anything
    needing a third line is a hard error, not a silent crop.
    """
    lines = []
    current = ""
    for word in text.split():
        candidate = word if not current else f"{current} {word}"
        if pen.textlength(candidate, font=font) <= limit:
            current = candidate
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    if len(lines) > 2:
        raise ValueError(f"summary overflows to {len(lines)} lines: {text!r}")
    return lines


def ensure_single_line(
    pen: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, limit: int
) -> None:
    """Headlines live on one line; abort if the text is too wide."""
    width = pen.textlength(text, font=font)
    if width > limit:
        raise ValueError(f"headline {width:.0f}px exceeds {limit}px: {text!r}")


# ---------------------------------------------------------------------------
# Page painter
# ---------------------------------------------------------------------------


class Page:
    """A blank sheet plus the drawing helpers for each page element."""

    def __init__(self) -> None:
        self.sheet = Image.new("RGB", (PAGE_W, PAGE_H), PAPER_BG)
        self.pen = ImageDraw.Draw(self.sheet)

    def centred(self, text: str, top: int, font, colour) -> None:
        """Draw `text` horizontally centred at vertical position `top`."""
        width = self.pen.textlength(text, font=font)
        self.pen.text(((PAGE_W - width) / 2, top), text, font=font, fill=colour)

    def hrule(self, top: int) -> None:
        """A hairline rule spanning the margins."""
        self.pen.line([MARGIN, top, PAGE_W - MARGIN, top], fill=DIVIDER, width=2)

    def draw_masthead(self) -> None:
        self.pen.rectangle([0, 0, PAGE_W, 148], fill=BAND_NAVY)
        self.centred("THE WORLD TODAY", 26, Type.masthead, (255, 255, 255))
        spaced = "F R I D A Y  ·  2 7  N O V E M B E R  2 0 2 6"
        self.centred(spaced, 106, Type.small, DATE_GOLD)

    def draw_kicker(self) -> None:
        self.centred("Five stories that defined the day", 160, Type.kicker, BODY_INK)
        self.hrule(196)

    def draw_story(self, index: int, story: Story) -> None:
        top = FIRST_ROW_Y + index * (ROW_HEIGHT + ROW_GAP)

        # Numbered disc on the left.
        self.pen.ellipse([48, top + 8, 104, top + 64], fill=story.accent)
        digit = str(index + 1)
        digit_w = self.pen.textlength(digit, font=Type.numeral)
        digit_x = 48 + (56 - digit_w) / 2
        self.pen.text((digit_x, top + 18), digit, font=Type.numeral, fill=(255, 255, 255))

        # Section label, headline, then the (max two-line) summary.
        self.pen.text((TEXT_LEFT, top + 2), story.section, font=Type.section, fill=story.accent)
        ensure_single_line(self.pen, story.headline, Type.headline, TEXT_WIDTH)
        self.pen.text((TEXT_LEFT, top + 30), story.headline, font=Type.headline, fill=HEAD_INK)
        wrapped = break_into_lines(self.pen, story.summary, Type.summary, TEXT_WIDTH)
        for offset, line in enumerate(wrapped):
            self.pen.text((TEXT_LEFT, top + 74 + offset * 30), line, font=Type.summary, fill=BODY_INK)

        # Hairline under every row except the last.
        if index < len(STORIES) - 1:
            self.pen.line(
                [MARGIN, top + ROW_HEIGHT - 4, PAGE_W - MARGIN, top + ROW_HEIGHT - 4],
                fill=DIVIDER,
                width=2,
            )

    def draw_footer(self) -> None:
        self.centred(
            "Summarised from major news outlets  ·  27 November 2026",
            966,
            Type.small,
            FAINT_INK,
        )
        self.centred("Code-rendered summary image", 992, Type.small, FAINT_INK)

    def save(self) -> None:
        TARGET.parent.mkdir(parents=True, exist_ok=True)
        self.sheet.save(TARGET, format="PNG", optimize=True)
        print(f"wrote {TARGET}  {TARGET.stat().st_size} bytes  {self.sheet.size}")


def build() -> None:
    page = Page()
    page.draw_masthead()
    page.draw_kicker()
    for position, story in enumerate(STORIES):
        page.draw_story(position, story)
    page.draw_footer()
    page.save()


if __name__ == "__main__":
    build()
