"""A head on open shoulders that stand free in a round body. When filled the bust is one white form."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'circle-user'
CATEGORY = 'status'
TAGS = 'avatar, account, profile, person'
STATUS = 'approved'


class White(seam):
    """a white form of the filled set only"""

    def form(self, w, longer=(0, 0), end=None):
        return outline(self.points)


def draw():
    return Icon(
        circle(),
        hole(round_form(12, 8.8, 3.6, 3.7)),
        line((7.4, 18), (7.4, 15.2, 2.4), (16.6, 15.2, 2.4), (16.6, 18)),
        White(*box(6.4, 14.2, 17.6, 18, 3, 3, .8, .8)),
    )
