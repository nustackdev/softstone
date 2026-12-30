"""Tank and engine in one mass between two wheels, a tail behind, the fork runs up to the handle."""
from softstone_icons.parts import *
from softstone_icons.pen import true_circle

LUCIDE = 'motorbike'
CATEGORY = 'things'
TAGS = 'motorcycle, bike, ride, vehicle'
STATUS = 'approved'
CURVE = 'half a wheel of ours is a flat foot, it stands where it should roll'


class hub(seam):
    """the white middle of a solid wheel, only when filled"""

    def form(self, *_):
        return true_circle(*self.points[0])


def draw():
    return Icon(
        line((11, 13), (4.9, 18), ink=True),
        line((12.8, 2.2), (15.8, 3.4, .8), (19.1, 18), ink=True),
        [[clear(wheel(x, 18, 3.9)), body(wheel(x, 18, 3.9)), hub((x, 18, 1.5))] for x in (4.9, 19.1)],
        line((1.8, 6), (8.6, 9.4), ink=True),
        body([(7.2, 9.6, .8), (10.8, 5.8, 1.8), (17.4, 5.8, .3), (18.4, 10.4, 1), (15, 14.2, 1.8), (9, 14.2, 2.4)]),
    )
