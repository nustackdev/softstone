"""A cab over one large wheel, a low bonnet with a pipe over a small one."""
from softstone_icons.parts import *
from softstone_icons.pen import outline, stroke, true_circle

LUCIDE = 'tractor'
CATEGORY = 'things'
TAGS = 'farm, field, agriculture, vehicle'
STATUS = 'approved'
CURVE = 'half a wheel of ours is a flat foot, it stands where it should roll'


class white(seam):
    """a white form of the filled set only"""

    def form(self, *_):
        return outline(self.points)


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
    big = 7.2, 15.6
    return Icon(
        line((18.6, 5), (18.6, 11), ink=True),
        line((3.2, 2.6), (11, 2.6, .8), (11, 10.2), ink=True), line((4.6, 2.6), (4.6, 11), ink=True),
        
        body([(10, 9.4, .3), (23, 9.4, 4), (23, 18.4, 1.4), (10, 18.4, .3)]),
        wheel_at(18.2, 18, 215, 325), clear(wheel(*big, 5.6)), body(wheel(*big, 5.6)),
        arch(arc(*big, 6.35, 200, 300)), hub((*big, 1.9)),
    )
