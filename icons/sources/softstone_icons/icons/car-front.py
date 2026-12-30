"""From the front: a windscreen over a wide bonnet with two lamps, and two mirrors."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'car-front'
CATEGORY = 'things'
TAGS = 'vehicle, drive, auto, traffic'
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
        [line((x, 17), (x, 21.4), ink=True) for x in (5, 19)],
        [line((12 + s * 10.2, 8), (12 + s * 7, 9.8), ink=True) for s in (-1, 1)],
        body(mirror([(1.8, 19, 2.4), (1.8, 11.8, 3), (4.9, 9.4, 1.2), (7, 3, 3)])),
        rim((4, 10.2), (20, 10.2)),
        white((8.7, 5.4, 1.6), (15.3, 5.4, 1.6), (16.8, 10, 1), (7.2, 10, 1)),
        dot(7.2, 14.1), dot(16.8, 14.1),
    )
