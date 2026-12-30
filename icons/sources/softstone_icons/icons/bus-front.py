"""A tall square front with its sign, a wide windscreen, two lamps and hanging mirrors."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'bus-front'
CATEGORY = 'things'
TAGS = 'public transport, coach, commute, traffic'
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
        [line((12 + s * 4.4, 18), (12 + s * 4.4, 22.4), ink=True) for s in (-1, 1)],
        [line((12 + s * 7, 5.6), (12 + s * 10, 5.6, 1.6), (12 + s * 10, 10.4), ink=True) for s in (-1, 1)],
        body(box(4.6, 1.3, 19.4, 20, 3.4, 3.4, 2.4, 2.4)),
        line((9.6, 6.2), (14.4, 6.2), filled=((9.4, 4.3), (14.6, 4.3))),
        rim((5.6, 11.2), (18.4, 11.2)),
        white(*box(6.8, 7, 17.2, 11.9, 1.4)),
        dot(9.5, 15.1), dot(14.5, 15.1),
    )
