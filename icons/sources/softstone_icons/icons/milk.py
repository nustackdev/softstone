"""A bottle with a wide neck under its cap, and a wave where the milk ends. Filled, the milk is solid and the bottle
above it stays open."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'milk'
CATEGORY = 'life'
TAGS = 'drink, bottle, dairy, breakfast'
STATUS = 'approved'


class Space(seam):
    """a form that is white in the filled set only"""

    def form(self, w, longer=(0, 0), end=None):
        return outline(self.points)


def draw():
    bottle = mirror([(5.4, 22.7, 4.4), (5.4, 10.6, 3), (8.4, 6.6, 2), (8.4, 1.3, .3)])
    return Icon(
        body(bottle),
        line((6.8, 2.3), (17.2, 2.3), ink=True),
        line((6.4, 14), (9.2, 12.6, 2), (14.8, 15.4, 2), (17.6, 14), ink=True),
        Space((10.4, 3.3, .7), (13.6, 3.3, .7), (13.6, 7.3, 2), (16.6, 11.3, 1.4), (16.6, 13.5, .7), (14.8, 14.4, 1.2),
              (9.2, 11.6, 1.2), (7.4, 12.5, .7), (7.4, 11.3, .4), (10.4, 7.3, 2)),
    )
