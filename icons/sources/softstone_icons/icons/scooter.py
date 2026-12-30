"""A deck between two small wheels, a tall stem and its grip."""
from softstone_icons.parts import *
from softstone_icons.pen import true_circle

LUCIDE = 'scooter'
CATEGORY = 'things'
TAGS = 'kick scooter, ride, e-scooter, micromobility'
STATUS = 'approved'
CURVE = 'half a wheel of ours is a flat foot, it stands where it should roll'


class hub(seam):
    """the white middle of a solid wheel, only when filled"""

    def form(self, *_):
        return true_circle(*self.points[0])


def draw():
    return Icon(
        line((4, 19), (12, 19, 2.4), (17.3, 10), ink=True, heavy=2.2),
        line((21.4, 2.6), (15.6, 2.6, .8), (19.4, 19), ink=True, heavy=2.2),
        [[clear(wheel(x, 19, 3)), body(wheel(x, 19, 3)), hub((x, 19, 1.2))] for x in (4.2, 19.6)],
    )
