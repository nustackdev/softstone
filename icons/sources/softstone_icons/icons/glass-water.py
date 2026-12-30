"""A tall glass that narrows to its foot, with a wave where the water ends. Filled, the water is solid and the glass
above it stays open."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'glass-water'
CATEGORY = 'life'
TAGS = 'drink, water, cup, thirst, hydration'
STATUS = 'approved'


class Space(seam):
    """a form that is white in the filled set only"""

    def form(self, w, longer=(0, 0), end=None):
        return outline(self.points)


def draw():
    return Icon(
        body([(3.4, 1.3, 1.8), (20.6, 1.3, 1.8), (18.7, 22.7, 5), (5.3, 22.7, 5)]),
        line((5, 11.2), (9, 9.6, 3), (15, 12.8, 3), (19, 11.2), ink=True),
        Space((5.64, 3.3, .7), (18.36, 3.3, .7), (17.7, 10.7, .7), (15, 11.8, 2.2), (9, 8.4, 2.2), (6.25, 9.4, .7)),
    )
