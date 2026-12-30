from softstone_icons.parts import *
from softstone_icons.pen import stroke, true_circle

LUCIDE = 'car'
CATEGORY = 'things'
TAGS = 'vehicle, drive, auto, transport'
STATUS = 'approved'
CURVE = 'half a wheel of ours is a flat foot, it stands where it should roll'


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
        body([(1, 18, 1.8), (1, 11, 3), (3.8, 5, 3), (12.4, 5, 3.6), (16.6, 9.6, 1.6), (23, 10.4, 3), (23, 18, 1.8)]),
        wheel_at(6.9, 17.3), wheel_at(17.1, 17.3),
    )
