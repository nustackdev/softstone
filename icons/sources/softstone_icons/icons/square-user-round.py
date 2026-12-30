"""The bust of `circle-user-round` in a plain sheet."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'square-user-round'
CATEGORY = 'status'
TAGS = 'avatar, account, profile, member'
STATUS = 'approved'


class White(seam):
    """a white form of the filled set only"""

    def form(self, w, longer=(0, 0), end=None):
        return outline(self.points)


def draw():
    return Icon(
        square(),
        hole(round_form(12, 8.6, 3.5)),
        line((7.4, 18), (7.4, 14.9, (2.8, 4.6)), (16.6, 14.9, (4.6, 2.8)), (16.6, 18)),
        White(*box(6.4, 13.9, 17.6, 18, (3.2, 5.6), (5.6, 3.2), .8, .8)),
    )
