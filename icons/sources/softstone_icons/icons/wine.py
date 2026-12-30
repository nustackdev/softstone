"""A glass with its level, a stem and a foot. When filled the wine is solid and the glass above it stays open."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'wine'
CATEGORY = 'life'
TAGS = 'drink, glass, bar, alcohol'
STATUS = 'approved'


class Space(seam):
    """a form that is white in the filled set only"""

    def form(self, w, longer=(0, 0), end=None):
        return outline(self.points)


def draw():
    glass = mirror([(5.2, 15.8, (6.8, 7.4)), (6.9, 1.3, .9)])
    return Icon(
        body(glass),
        line((7, 8.2), (17, 8.2), ink=True),
        Space((8.7, 3.3, .7), (15.3, 3.3, .7), (16.3, 7.2, .7), (7.7, 7.2, .7), longer=0),
        line((12, 14.8), (12, 21.7), ink=True),
        line((7, 21.7), (17, 21.7)),
    )
