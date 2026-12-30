"""Two glasses that meet in a narrow neck, between two level caps. When filled the sand is in the lower one."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'hourglass'
CATEGORY = 'people'
TAGS = 'wait, loading, time, pending'
STATUS = 'approved'
ALLOWED = {'thick': 'the four sides of both glasses meet in the neck'}


class White(seam):
    """a white form of the filled set only"""

    def form(self, w, longer=(0, 0), end=None):
        return outline(self.points)


def draw():
    upper = [(5.4, 1.5, .3), (18.6, 1.5, .3), (18.6, 7, 3.4), (13.5, 12.1, .8), (10.5, 12.1, .8), (5.4, 7, 3.4)]
    return Icon(
        body(upper), body(turn(upper, 180)), White(*grow(upper, -LINE)),
        line((4, 2.5), (20, 2.5), ink=True), line((4, 21.5), (20, 21.5), ink=True),
    )
