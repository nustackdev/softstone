"""A straight neck with a lip, a firm base, and the level of the liquid. When filled the liquid is solid and the glass
above it stays open."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'flask-conical'
CATEGORY = 'things'
TAGS = 'experiment, lab, chemistry, test'
STATUS = 'approved'


class Space(seam):
    """a form that is white in the filled set only"""

    def form(self, w, longer=(0, 0), end=None):
        return outline(self.points)


def draw():
    return Icon(
        body([(8.5, 1.3, .3), (15.5, 1.3, .3), (15.5, 8.6, 1.6), (22.8, 22.7, 4), (1.2, 22.7, 4), (8.5, 8.6, 1.6)]),
        line((7, 2.3), (17, 2.3), ink=True),
        line((6.2, 15.2), (17.8, 15.2), ink=True),
        Space((10.5, 3.3, .7), (13.5, 3.3, .7), (13.5, 9.1, 2), (16.15, 14.2, .7), (7.85, 14.2, .7), (10.5, 9.1, 2)),
    )
