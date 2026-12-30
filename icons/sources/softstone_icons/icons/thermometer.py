"""A tube on a true round bulb beside its scale. Filled, it is full up to its level."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'thermometer'
CATEGORY = 'things'
TAGS = 'temperature, heat, weather, fever'
STATUS = 'approved'
CURVE = 'a bulb of ours has flat shoulders, the thermometer became a bottle'


class Space(seam):
    """a form that is white in the filled set only"""

    def form(self, w, longer=(0, 0), end=None):
        return outline(self.points)


def draw():
    x, y, r = 9.4, 17, 5.9
    at = math.degrees(math.asin(3 / r))
    return Icon(
        body([(x - 3, 1, 3), (x + 3, 1, 3), arc(x, y, r, at - 90, 270 - at)]),
        Space(*box(x - 1, 3, x + 1, 9, 1, 1, .7, .7)),
        dot(x, y, 1.7, ink=True),
        line((15.4, 3.8), (20, 3.8)), line((15.4, 8.3), (20, 8.3)),
    )
