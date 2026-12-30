"""A tall and a wide board over each other. Filled, white lines part what they share from the rest."""
from softstone_icons.parts import *
from softstone_icons.pen import both, cut, outline

LUCIDE = 'ratio'
CATEGORY = 'layout'
TAGS = 'aspect, format, crop, portrait, landscape'
STATUS = 'approved'


class Shared(seam):
    """white in the filled set only: the line of one form where it runs inside the other"""

    def __init__(self, one, other):
        super().__init__(*one)
        self.other = other

    def form(self, w, longer=(0, 0), end=None):
        return both(cut(outline(self.points), outline(grow(self.points, -LINE))), outline(self.other))


def draw():
    one, two = box(5.7, 1.5, 18.3, 22.5, 3), box(1.5, 5.7, 22.5, 18.3, 3)
    return Icon(body(one), body(two), Shared(one, two), Shared(two, one))
