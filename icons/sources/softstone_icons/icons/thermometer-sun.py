"""The tube of thermometer beside the left half of a sun."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'thermometer-sun'
CATEGORY = 'things'
TAGS = 'hot, heat, summer, weather, warm'
STATUS = 'approved'
CURVE = 'a bulb of ours has flat shoulders, the thermometer became a bottle'


class Space(seam):
    """a form that is white in the filled set only"""

    def form(self, w, longer=(0, 0), end=None):
        return outline(self.points)


def draw():
    x, y = 17.6, 17.6
    r = 5.4
    at = math.degrees(math.asin(3 / r))
    return Icon(
        body([(x - 3, 1, 3), (x + 3, 1, 3), arc(x, y, r, at - 90, 270 - at)]),
        Space(*box(x - 1, 3, x + 1, 9, 1, 1, .7, .7)),
        dot(x, y, 1.4, ink=True),
        body([(7, 5.4, (4.2, 3.4)), (11.4, 5.4, .85), (11.4, 13.8, .85), (7, 13.8, (3.4, 4.2))]),
        opening(box(8.9, 7.4, 13, 11.8, 0)),
        line((1.2, 9.6), (5, 9.6)),
        line((10.4, 1), (10.4, 3.7)), [line(*turn([(11, 0), (11, 3.2)], a, 11, 9.6)) for a in (-45, -135)],
    )
