"""A paper cup with its lid and a bent straw, and a wave where the soda ends. Filled, the soda is solid."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'cup-soda'
CATEGORY = 'life'
TAGS = 'drink, soft drink, cola, straw, takeaway, juice'
STATUS = 'approved'


class Space(seam):
    """a form that is white in the filled set only"""

    def form(self, w, longer=(0, 0), end=None):
        return outline(self.points)


def draw():
    return Icon(
        body([(4, 6.6, .3), (20, 6.6, .3), (18.2, 22.7, 4), (5.8, 22.7, 4)]),
        line((2.2, 7.6), (21.8, 7.6), ink=True),
        line((11.8, 7), (12.7, 2.2, 1), (16.6, 2.2), ink=True),
        line((5.6, 14), (9.1, 12.8, 2.6), (14.9, 15.2, 2.6), (18.4, 14), ink=True),
        Space((6.2, 8.6, .7), (17.8, 8.6, .7), (17.25, 13.5, .7), (14.9, 14.2, 1.6), (9.1, 11.8, 1.6),
              (6.65, 12.7, .7)),
    )
