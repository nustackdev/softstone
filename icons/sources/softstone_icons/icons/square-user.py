"""The bust of `circle-user` in a plain sheet."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'square-user'
CATEGORY = 'status'
TAGS = 'avatar, account, profile, person'
STATUS = 'approved'


class White(seam):
    """a white form of the filled set only"""

    def form(self, w, longer=(0, 0), end=None):
        return outline(self.points)


def draw():
    return Icon(
        square(),
        hole(round_form(12, 8.8, 3.6, 3.7)),
        line((7.4, 18), (7.4, 15.2, 2.4), (16.6, 15.2, 2.4), (16.6, 18)),
        White(*box(6.4, 14.2, 17.6, 18, 3, 3, .8, .8)),
    )
