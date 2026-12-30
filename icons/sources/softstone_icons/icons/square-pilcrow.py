"""The sign of `pilcrow` in a plain sheet. When filled its bowl is one white form."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'square-pilcrow'
CATEGORY = 'status'
TAGS = 'paragraph, text, formatting marks, writing'
STATUS = 'approved'


class White(seam):
    """a white form of the filled set only"""

    def form(self, w, longer=(0, 0), end=None):
        return outline(self.points)


def draw():
    return Icon(
        square(), line((16.6, 7.2), (6.9, 7.2, 2.8), (6.9, 12.8, 2.8), (11.4, 12.8)),
        line((11.4, 7.2), (11.4, 17.2)), line((15.6, 6.2), (15.6, 17.2)),
        White(*box(5.9, 6.2, 12.4, 13.8, 3.8, 0, 0, 3.8)),
    )
