"""A plain sheet with a ribbon that hangs over it. When filled the ribbon is one white form."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'album'
CATEGORY = 'media'
TAGS = 'collection, cover, photos, record, book'
STATUS = 'approved'


class White(seam):
    """a white form of the filled set only"""

    def form(self, w, longer=(0, 0), end=None):
        return outline(self.points)


def draw():
    return Icon(
        square(),
        line((9.8, 2.5), (9.8, 11.8, .3), (13.3, 9.1, .8), (16.8, 11.8, .3), (16.8, 2.5),
             filled=((9.8, 5), (9.8, 11.8, .3), (13.3, 9.1, .8), (16.8, 11.8, .3), (16.8, 5))),
        White((8.8, 3.5, .8), (17.8, 3.5, .8), (17.8, 13.8, .9), (13.3, 10.35, .8), (8.8, 13.8, .9)),
    )
