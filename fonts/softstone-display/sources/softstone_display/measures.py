"""Heights and weights. One unit is 1/72 of the x-height, y points up, 0 is the baseline."""
from dataclasses import dataclass, fields

# ---------- heights
X_HEIGHT = 72
CAP_HEIGHT = 97
ASCENDER = 104
DESCENDER = -28
OVERSHOOT = 1.1  # how far a round form goes over the line, so it does not look smaller than a flat one


# ---------- weights
@dataclass(frozen=True)
class Ends:
    """A white or a kerning value with its own number at both ends, for the tables SIDES and KERN. A plain number there
    follows the weight by itself; see share_of."""

    bold: float
    regular: float
    black: float


@dataclass(frozen=True)
class Weight:
    """How thick the strokes are and how wide the letters. Widths and corners of single glyphs are shares of these.

    A number that was found by eye for Bold follows the weight in one of two ways, and Bold always gets it unchanged:

        w.by_stem(16.4)                       it grows as the stem does; by_bar, by_width and so on do the same
        w.at(36, regular=30, black=41)        both ends have a value of their own, found by eye

    Take the first where it looks right. The second is for places no rule reaches."""

    name: str
    number: int  # the weight class in the font file: 400, 500, 600, 700, 900
    place: float  # where the weight stands: -1 is Regular, 0 Bold, 1 Black
    stem: float  # an upright stroke
    bar: float  # a level stroke; thinner, because it looks heavier than it is
    tight_bar: float  # a level stroke where three share one height: e s B S 3 8
    width: float  # what the widths of straight and open letters are a share of
    round_width: float  # the width of o
    inner_corner: float  # where a stroke meets a stem: small, but always seen as round
    white: float = 1  # the space between letters, as a share of the space in Bold
    kerning: float = 1  # the same for kerning

    # ---------- numbers found for Bold
    def at(self, bold, *, regular, black):
        """a number with its own value at both ends; the weights between Regular and Bold lie on a straight line"""
        return bold + ((regular if self.place < 0 else black) - bold) * abs(self.place)

    def share_of(self, share, value):
        """a value of SIDES or KERN in this weight: a plain number times the share, or what its Ends say"""
        if isinstance(value, Ends):
            return self.at(value.bold, regular=value.regular, black=value.black)
        return value * share

    def by_stem(self, bold):
        """for upright and slanted strokes and the corners at their ends"""
        return bold * (self.stem / BOLD.stem)

    def by_bar(self, bold):
        """for level strokes"""
        return bold * (self.bar / BOLD.bar)

    def by_tight_bar(self, bold):
        """for level strokes where three share one height"""
        return bold * (self.tight_bar / BOLD.tight_bar)

    def by_width(self, bold):
        """for widths, and for places across a letter"""
        return bold * (self.width / BOLD.width)

    def by_inner_corner(self, bold):
        """for small corners where strokes meet"""
        return bold * (self.inner_corner / BOLD.inner_corner)

    # ---------- what follows from the numbers above
    @property
    def word_white(self):
        """the space between words, as a share of the one in Bold: it changes half as much as that of letters"""
        return (1 + self.white) / 2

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


# The two ends and Bold are drawn: their numbers were found by eye.
REGULAR = Weight('Regular', 400, -1, stem=12.6, bar=11.4, tight_bar=10.9, width=58.8, round_width=66, inner_corner=4.4,
                 white=1.22)
BOLD = Weight('Bold', 700, 0, stem=18.6, bar=16.2, tight_bar=15, width=63, round_width=70, inner_corner=4.8)
BLACK = Weight('Black', 900, 1, stem=24.6, bar=20, tight_bar=16.8, width=69, round_width=76.5, inner_corner=5.7,
               white=.84, kerning=.9)


def between(name, number, place):
    """A weight between Regular and Bold. Nothing in it is drawn or tuned: every number lies between the two."""
    share = {f.name: getattr(REGULAR, f.name) + (getattr(BOLD, f.name) - getattr(REGULAR, f.name)) * (place + 1)
             for f in fields(Weight) if f.type is float}
    return Weight(**share | {'name': name, 'number': number, 'place': place})


MEDIUM = between('Medium', 500, -2 / 3)
SEMIBOLD = between('SemiBold', 600, -1 / 3)

WEIGHTS = (REGULAR, MEDIUM, SEMIBOLD, BOLD, BLACK)
