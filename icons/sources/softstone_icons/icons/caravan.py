"""A rounded box on one wheel with a window, a door and a hitch in front."""
from softstone_icons.parts import *
from softstone_icons.pen import outline, stroke, true_circle

LUCIDE = 'caravan'
CATEGORY = 'things'
TAGS = 'camper, trailer, camping, holiday, mobile home'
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
        line((18, 17.6), (23, 17.6), ink=True),
        body(box(1, 3.5, 20, 18.6, FIRM, 6.4, 1.8, 1.8)),
        rim((2, 8.3), (7, 8.3, 1.4), (7, 12.5), (2, 12.5)),
        rim((11, 17.6), (11, 8.3, 1.4), (15, 8.3, 1.4), (15, 17.6)),
        white(*box(3.4, 7.2, 8, 11.6, 1.2)), white(*box(11.6, 7.2, 15.8, 16.6, 1.4, 1.4, 1, 1)),
        wheel_at(6.7, 17.8, end=325),
    )
