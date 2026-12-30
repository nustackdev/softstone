"""The front of a car, a sign on its roof."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'car-taxi-front'
CATEGORY = 'things'
TAGS = 'cab, taxi, ride, hire'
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
        [line((x, 18.6), (x, 22.8), ink=True) for x in (5, 19)],
        [line((12 + s * 10.2, 9.6), (12 + s * 7, 11.4), ink=True) for s in (-1, 1)],
        body(mirror([(1.8, 20.6, 2.4), (1.8, 13.4, 3), (4.9, 11, 1.2), (7, 4.9, 3)])),
        rim((4, 11.8), (20, 11.8)),
        white((8.7, 7.3, 1.6), (15.3, 7.3, 1.6), (16.8, 11.6, 1), (7.2, 11.6, 1)),
        dot(7.2, 15.7), dot(16.8, 15.7),
        line((8.6, 2.1), (15.4, 2.1), ink=True, heavy=2.2),
    )
