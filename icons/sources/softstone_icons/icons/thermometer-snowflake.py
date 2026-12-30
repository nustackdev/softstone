"""The tube of thermometer beside the left half of a snowflake."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'thermometer-snowflake'
CATEGORY = 'things'
TAGS = 'cold, frost, winter, freeze, weather'
STATUS = 'approved'
CURVE = 'a bulb of ours has flat shoulders, the thermometer became a bottle'
ALLOWED = {'thick': 'the arms of the flake cross in one point'}


class Space(seam):
    """a form that is white in the filled set only"""

    def form(self, w, longer=(0, 0), end=None):
        return outline(self.points)


def draw():
    x, y, s = 17.6, 17.6, .84       # s is the size of the flake, its middle stands at (9.8, 11.4)
    r = 5.4
    at = math.degrees(math.asin(3 / r))

    def flake(points, k):
        return line(*[(9.8 + (a - 12) * s, 11.4 + (b - 12) * s) for a, b in turn(points, -60 * k)], ink=True)

    return Icon(
        body([(x - 3, 1, 3), (x + 3, 1, 3), arc(x, y, r, at - 90, 270 - at)]),
        Space(*box(x - 1, 3, x + 1, 9, 1, 1, .7, .7)),
        dot(x, y, 1.4, ink=True),
        flake([(8.8, 1.8), (12, 5.6), (12, 18.4), (8.8, 22.2)], 0),
        [[flake([(12, 12), (12, 5.6)], k), flake([(8.8, 1.8), (12, 5.6), (15.2, 1.8)], k)] for k in (1, 2)],
    )
