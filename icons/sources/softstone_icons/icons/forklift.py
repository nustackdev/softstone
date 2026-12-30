"""A low body with a cab, a tall mast and the fork in front."""
from softstone_icons.parts import *
from softstone_icons.pen import true_circle

LUCIDE = 'forklift'
CATEGORY = 'things'
TAGS = 'warehouse, lift, pallet, logistics'
STATUS = 'approved'
CURVE = 'half a wheel of ours is a flat foot, it stands where it should roll'


class hub(seam):
    """the white middle of a solid wheel, only when filled"""

    def form(self, *_):
        return true_circle(*self.points[0])


def draw():
    return Icon(
        line((3.6, 11), (3.6, 2.8, 1.6), (9.2, 2.8, 1.8), (11.8, 11), ink=True),
        body([(1, 9.6, 2.4), (14, 9.6, 2), (14, 18.6, .8), (1, 18.6, 1.8)]),
        line((13, 13), (17, 13), ink=True), line((17, 1.4), (17, 18.8, .8), (22.9, 18.8), ink=True),
        [[clear(wheel(x, 17.8, 2.9)), body(wheel(x, 17.8, 2.9)), hub((x, 17.8, 1.2))] for x in (4.1, 11.2)],
    )
