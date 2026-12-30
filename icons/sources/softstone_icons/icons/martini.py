"""A wide pointed glass with its level, a stem and a foot. Filled, the drink is solid and the glass is open above."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'martini'
CATEGORY = 'life'
TAGS = 'cocktail, drink, bar, alcohol, party'
STATUS = 'approved'


class Space(seam):
    """a form that is white in the filled set only"""

    def form(self, w, longer=(0, 0), end=None):
        return outline(self.points)


def draw():
    return Icon(
        body([(1.2, 1.4, 1.6), (22.8, 1.4, 1.6), (12, 14.6, 2.2)]),
        line((6.4, 6.4), (17.6, 6.4), ink=True),
        Space((5.5, 3.4, .7), (18.5, 3.4, .7), (16.9, 5.4, .7), (7.1, 5.4, .7)),
        line((12, 12.6), (12, 21.7), ink=True),
        line((7, 21.7), (17, 21.7)),
    )
