"""A round head on shoulders that fall in one arch, free in a round body. When filled the bust is one white form."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'circle-user-round'
CATEGORY = 'status'
TAGS = 'avatar, account, profile, member'
STATUS = 'approved'


class White(seam):
    """a white form of the filled set only"""

    def form(self, w, longer=(0, 0), end=None):
        return outline(self.points)


def draw():
    return Icon(
        circle(),
        hole(round_form(12, 8.6, 3.5)),
        line((7.4, 18), (7.4, 14.9, (2.8, 4.6)), (16.6, 14.9, (4.6, 2.8)), (16.6, 18)),
        White(*box(6.4, 13.9, 17.6, 18, (3.2, 5.6), (5.6, 3.2), .8, .8)),
    )
