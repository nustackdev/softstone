"""A wide gable and a rolling door with two slats."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'warehouse'
CATEGORY = 'things'
TAGS = 'storage, depot, logistics, garage'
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
        body(mirror([(1.5, 22.5, 1.6), (1.5, 7.4, 3), (12, 1, 4)])),
        rim((6, 22.5), (6, 11.2, 1.4), (18, 11.2, 1.4), (18, 22.5)), opening(box(7, 20, 17, 24, 0)),
        white(*box(6, 10.6, 18, 24, 1.4, 1.4, 0, 0)),
        line((5, 14.7), (19, 14.7), ink=True), line((5, 18.6), (19, 18.6), ink=True),
    )
