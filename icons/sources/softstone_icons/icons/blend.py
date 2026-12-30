"""Two round forms that lie over each other. Filled, white lines part what they share from the rest."""
from softstone_icons.parts import *
from softstone_icons.pen import both, cut, outline

LUCIDE = 'blend'
CATEGORY = 'layout'
TAGS = 'mix, overlap, opacity, transparency, mode'
STATUS = 'approved'


class Shared(seam):
    """white in the filled set only: the line of one form where it runs inside the other"""

    def __init__(self, one, other):
        super().__init__(*one)
        self.other = other

    def form(self, w, longer=(0, 0), end=None):
        return both(cut(outline(self.points), outline(grow(self.points, -LINE))), outline(self.other))


def draw():
    one, two = round_form(9.1, 9.1, 7.9), round_form(14.9, 14.9, 7.9)
    return Icon(body(one), body(two), Shared(one, two), Shared(two, one))
