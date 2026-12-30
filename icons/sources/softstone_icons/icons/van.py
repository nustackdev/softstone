"""One long box with a short nose and a window over the front wheel."""
from softstone_icons.parts import *
from softstone_icons.pen import outline, stroke, true_circle

LUCIDE = 'van'
CATEGORY = 'things'
TAGS = 'delivery, minibus, transport, vehicle'
STATUS = 'approved'
CURVE = 'half a wheel of ours is a flat foot, it stands where it should roll'


class white(seam):
    """a white form of the filled set only"""

    def form(self, *_):
        return outline(self.points)


class rim(line):
    """a line of the outlined set only, a white form takes its place when filled"""

    def when_filled(self):
        return opening(self.points)


class hub(seam):
    """the white middle of a solid wheel, only when filled"""

    def form(self, *_):
        return true_circle(*self.points[0])


class arch(seam):
    """the white over the upper half of a solid wheel, only when filled"""

    def form(self, *_):
        return stroke(self.points, 1.5)


def wheel_at(x, y, start=200, end=340):
    """a ring the body rests on"""
    return [clear(wheel(x, y, 2.9)), body(wheel(x, y, 2.9)), hub((x, y, 1.2)), arch(arc(x, y, 3.65, start, end))]


def draw():
    return Icon(
        body([(1, 4.2, 4), (15.6, 4.2, 3.6), (19.8, 11, 1.2), (23, 11.8, (2, 2.6)), (23, 18.6, 1.8), (1, 18.6, 1.8)]),
        rim((11.4, 5.2), (11.4, 12, 1.4), (20, 12)),
        white((11.6, 6.6, 1.2), (14.7, 6.6, 1.8), (17.6, 11.4, 1), (11.6, 11.4, 1.2)),
        wheel_at(6.8, 17.8), wheel_at(17, 17.8),
    )
