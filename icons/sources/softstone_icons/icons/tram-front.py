"""A square front under its wire: two panes, two lamps, splayed rails."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'tram-front'
CATEGORY = 'things'
TAGS = 'streetcar, public transport, trolley, railway'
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
        line((7.4, 18), (4.6, 22.7), ink=True), line((16.6, 18), (19.4, 22.7), ink=True),
        line((7, 2), (17, 2), ink=True), line((12, 2.2), (12, 6), ink=True),
        body(box(3.6, 4.6, 20.4, 19.6, 3.4, 3.4, 2.4, 2.4)),
        rim((4.6, 10.7), (19.4, 10.7)), rim((12, 5.6), (12, 10.7)),
        white(*box(6, 6.9, 11, 11.2, 1.4)), white(*box(13, 6.9, 18, 11.2, 1.4)),
        dot(8.5, 14.7), dot(15.5, 14.7),
    )
