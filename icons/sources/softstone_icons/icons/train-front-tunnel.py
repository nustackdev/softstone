"""The front of a train under a vault."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'train-front-tunnel'
CATEGORY = 'things'
TAGS = 'subway, metro, underground, railway'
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
        line((2.1, 22.4), (2.1, 2.2, (12, 9.9)), (21.9, 2.2, (9.9, 12)), (21.9, 22.4), ink=True),
        line((9.3, 19), (7.2, 22.4), ink=True), line((14.7, 19), (16.8, 22.4), ink=True),
        body(box(5, 5, 19, 20, (6.4, 6.6), (6.6, 6.4), 2.6, 2.6)),
        rim((6, 11.2), (18, 11.2)),
        white(*box(7.4, 7.4, 16.6, 11.9, 3, 3, 1, 1)),
        dot(9.9, 15.1), dot(14.1, 15.1),
    )
