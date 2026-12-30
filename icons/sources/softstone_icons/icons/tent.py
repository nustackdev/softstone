"""A steep tent, its poles cross at the top."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'tent'
CATEGORY = 'things'
TAGS = 'camping, outdoor, tipi, camp'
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
        line((13.6, 1.4), (10.4, 7), ink=True), line((10.4, 1.4), (13.6, 7), ink=True),
        body([(12, 2, 1), (23.4, 22.6, 1.6), (.6, 22.6, 1.6)]),
        rim((7.2, 21.6), (12, 13, 1), (16.8, 21.6)),
        white((12, 11.8, 1.2), (17, 20.4, .4), (7, 20.4, .4)),
    )
