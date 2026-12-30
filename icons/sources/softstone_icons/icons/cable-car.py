"""A cabin with two panes that hangs from a slanted rope."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'cable-car'
CATEGORY = 'things'
TAGS = 'gondola, ski lift, ropeway, mountain'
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
        line((1.8, 6.2), (22.2, 1.8), ink=True), line((12, 4), (12, 10), ink=True),
        body(box(3, 9, 21, 22.7, 3.4, 3.4, 5.6, 5.6)),
        rim((4, 16.2), (20, 16.2)), rim((12, 10), (12, 16.2)),
        white(*box(5.4, 11.4, 11, 16.6, 1.4)), white(*box(13, 11.4, 18.6, 16.6, 1.4)),
    )
