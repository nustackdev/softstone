"""The truck, a bolt in the open corner of its box."""
from softstone_icons.parts import *
from softstone_icons.pen import stroke, true_circle

LUCIDE = 'truck-electric'
CATEGORY = 'things'
TAGS = 'ev, delivery, electric vehicle, transport, green'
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


def wheel_at(x, y, start=200, end=340):
    """a ring the body rests on"""
    return [clear(wheel(x, y, 2.9)), body(wheel(x, y, 2.9)), hub((x, y, 1.2)), arch(arc(x, y, 3.65, start, end))]


def draw():
    return Icon(
        body(box(1, 3.5, 13.4, 18.6, FIRM, 2.4, .3, 1.8)),
        clear(box(-1, 0, 8.7, 11.4, 0)),
        body([(11.4, 7.6, .3), (19.4, 7.6, 2), (23, 12.4, 2), (23, 18.6, 1.8), (11.4, 18.6, .3)]),
        seam((14.4, 6.4), (14.4, 11.4), longer=0),
        line((5.5, 1.6), (2, 5.5, .8), (6.4, 5.5, .8), (3, 9.2)),
        wheel_at(6.6, 17.8), wheel_at(17, 17.8),
    )
