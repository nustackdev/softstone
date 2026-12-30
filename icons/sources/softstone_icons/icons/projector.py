"""A low box with a lens in front of it, and three rays."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'projector'
CATEGORY = 'media'
TAGS = 'beamer, slides, movie, present, film'
STATUS = 'approved'


class White(seam):
    """a white form of the filled set only"""

    def form(self, w, longer=(0, 0), end=None):
        return outline(self.points)


def draw():
    return Icon(
        body(box(1.5, 10.5, 22.5, 21, 3.4)), line((16.6, 15.75), (19, 15.75)),
        over(body(round_form(9.4, 12.2, 4.1))), White(*round_form(9.4, 12.2, 1.6)),
        line((9.4, 1.7), (9.4, 5.6)), line((3, 3.6), (5.6, 6.2)), line((15.8, 3.6), (13.2, 6.2)),
    )
