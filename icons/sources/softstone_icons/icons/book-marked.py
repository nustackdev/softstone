"""The closed book with a ribbon that hangs over its cover. When filled the ribbon is one white form."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'book-marked'
CATEGORY = 'writing'
TAGS = 'bookmark, saved place, reading, favourite'
STATUS = 'approved'


class White(seam):
    """a white form of the filled set only"""

    def form(self, w, longer=(0, 0), end=None):
        return outline(self.points)


def draw():
    return Icon(
        body(box(3.5, 1.5, 20.5, 22.5, 6, FIRM, 1.4, 6)),
        line((20.5, 17), (4.5, 17, 3), (4.5, 20), filled=((20.5, 17), (7, 17))),
        opening(box(17.6, 18, 23, 20.5, 0)),
        line((9.4, 2.5), (9.4, 11.8, .3), (12.7, 9.3, .8), (16, 11.8, .3), (16, 2.5),
             filled=((9.4, 5), (9.4, 11.8, .3), (12.7, 9.3, .8), (16, 11.8, .3), (16, 5))),
        White((8.4, 3.5, .8), (17, 3.5, .8), (17, 13.8, .9), (12.7, 10.55, .8), (8.4, 13.8, .9)),
    )
