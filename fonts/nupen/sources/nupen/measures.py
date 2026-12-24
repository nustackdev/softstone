"""Heights and weights. One unit is 1/72 of the x-height, y points up, 0 is the baseline."""
from dataclasses import dataclass

# ---------- heights
X_HEIGHT = 72
CAP_HEIGHT = 97
ASCENDER = 104
DESCENDER = -28
OVERSHOOT = 1.1  # how far a round form goes over the line, so it does not look smaller than a flat one


# ---------- weights
@dataclass(frozen=True)
class Weight:
    """How thick the strokes are and how wide the letters. Widths and corners of single glyphs are shares of these."""

    name: str
    number: int  # the weight class in the font file: 500, 700, 900
    stem: float  # an upright stroke
    bar: float  # a level stroke; thinner, because it looks heavier than it is
    tight_bar: float  # a level stroke where three share one height: e s B S 3 8
    width: float  # what the widths of straight and open letters are a share of
    round_width: float  # the width of o
    inner_corner: float  # where a stroke meets a stem: small, but always seen as round
    white: float = 1  # the space between letters, as a share of the space in Bold
    kerning: float = 1  # the same for kerning
    drawn: bool = False  # True once every glyph was drawn and judged in this weight; only then a font is built

    @property
    def bowl_width(self):
        """the width of n and of every letter with the shared bend: a b d g h p q u y"""
        return self.width + 1.5

    @property
    def corner(self):
        """the corner at the end of a stem: a little under half of it, so the end stays flat and stands"""
        return .46 * self.stem

    # Capitals are larger, so with the same strokes they would look too light.
    @property
    def cap_stem(self):
        return self.stem * 1.06

    @property
    def cap_bar(self):
        return self.bar * 1.05

    @property
    def cap_tight_bar(self):
        return self.tight_bar * 1.09

    @property
    def cap_corner(self):
        return .46 * self.cap_stem


BOLD = Weight('Bold', 700, stem=18.6, bar=16.2, tight_bar=15, width=63, round_width=70, inner_corner=4.8, drawn=True)

# Not drawn yet. These numbers are calculated, nobody has judged a glyph made with them. Many glyphs hold numbers
# that were found for Bold and do not follow the weight, so expect to draw, not only to tune these lines.
MEDIUM = Weight('Medium', 500, stem=14.4, bar=12.8, tight_bar=12.3, width=60, round_width=67.5, inner_corner=4,
                white=9 / 7.8)
BLACK = Weight('Black', 900, stem=24, bar=20.6, tight_bar=17.6, width=66.5, round_width=73, inner_corner=6,
               white=5.8 / 7.8, kerning=.85)

WEIGHTS = (MEDIUM, BOLD, BLACK)
