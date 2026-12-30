"""A ribbon in a wide V that holds a round disc."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'medal'
CATEGORY = 'life'
TAGS = 'award, prize, winner, rank, best'
STATUS = 'approved'


class Space(seam):
    """a form that is white in the filled set only"""

    def form(self, w, longer=(0, 0), end=None):
        return outline(self.points)


def draw():
    disc = round_form(12, 16.4, 6.4)
    return Icon(
        body(mirror([(8, 13, .3), (1.6, 1.2, 1.4), (8.6, 1.2, 1.4), (12, 6.6, 1)])), clear(disc),
        Space(*grow(disc, 1.6)), body(disc), dot(12, 16.4, 1.8),
    )
