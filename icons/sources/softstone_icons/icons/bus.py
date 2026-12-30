"""A long box from the side with a row of windows, on the wheels of `truck` and `car`."""
from softstone_icons.parts import *
from softstone_icons.pen import outline, stroke, true_circle

LUCIDE = 'bus'
CATEGORY = 'things'
TAGS = 'public transport, coach, commute, vehicle'
STATUS = 'approved'
CURVE = 'half a wheel of ours is a flat foot, it stands where it should roll'


class Space(seam):
    """a form that is white in the filled set only"""

    def form(self, w, longer=(0, 0), end=None):
        return outline(self.points)


class hub(seam):
    """the white middle of a solid wheel, only when filled"""
    def form(self, *_):
        return true_circle(*self.points[0])


class arch(seam):
    """the white over the upper half of a solid wheel, only when filled"""
    def form(self, *_):
        return stroke(self.points, 1.5)


def wheel_at(x, y):
    """a ring the body rests on"""
    return [clear(wheel(x, y, 2.9)), body(wheel(x, y, 2.9)), hub((x, y, 1.2)), arch(arc(x, y, 3.65, 200, 340))]


def draw():
    return Icon(
        body([(1, 3.5, FIRM), (19.8, 3.5, 3.4), (23, 11, 2), (23, 18.6, 1.8), (1, 18.6, 1.8)]),
        line((2, 11.4), (22, 11.4), filled=((3.6, 8), (6.6, 8))),
        [line((x, 4.5), (x, 11), filled=((x - 1.8, 8), (x - 2.8, 8))) for x in (8.4, 15)],
        [Space(*box(l, 6.1, l + 4.4, 11, 1.2)) for l in (3.2, 9.5)],
        Space((15.8, 6.1, 1.2), (19, 6.1, 1.2), (20.6, 11, 1.2), (15.8, 11, 1.2)),
        wheel_at(6.8, 17.8), wheel_at(17, 17.8),
    )
