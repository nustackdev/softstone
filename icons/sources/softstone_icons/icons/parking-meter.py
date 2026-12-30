"""A head on a post, a dial with its hand and a slot below it."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'parking-meter'
CATEGORY = 'things'
TAGS = 'street parking, coin, pay, time'
STATUS = 'approved'


class white(seam):
    """a white form of the filled set only"""

    def form(self, *_):
        return outline(self.points)


class rim(line):
    """a line of the outlined set only, a white form takes its place when filled"""

    def when_filled(self):
        return opening(self.points)


def draw():
    return Icon(
        line((12, 16), (12, 22.8), ink=True),
        body(mirror([(5.6, 17.6, 2.6), (3.6, 9, 2.4), (3.6, 1.2, (5, 6.8))])),
        rim((4.8, 9.6), (19.2, 9.6)),
        white(*box(6, 3.6, 18, 9.8, 4, 4, 1.2, 1.2)),
        line((11.6, 10.2), (14.2, 6), ink=True),
        line((9.6, 13.1), (14.4, 13.1)),
    )
