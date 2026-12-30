"""A round body and the edge of the moon before it. Filled, a crescent is lit and a thin rim closes the round."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'eclipse'
CATEGORY = 'things'
TAGS = 'sun, moon, astronomy, dark, shadow'
STATUS = 'approved'
CURVE = 'sun and moon are round, a squircle with a bite is a tile'


class Space(seam):
    """a form that is white in the filled set only"""

    def form(self, w, longer=(0, 0), end=None):
        return outline(self.points)


def draw():
    x, y, r = 17.2, 6.8, 7.2        # the moon, its edge meets the rim above and at the right
    apart = math.dist((12, 12), (x, y))
    far, near = 8.5, r + 1          # the white: inside the rim and inside the line of the moon
    a = math.degrees(math.acos((far * far + apart * apart - near * near) / (2 * far * apart)))
    b = math.degrees(math.acos((near * near + apart * apart - far * far) / (2 * near * apart)))
    return Icon(
        body(wheel(12, 12, 10.5)),
        line(arc(x, y, r, 45, 225), filled=[arc(x, y, r, 90, 180)]),
        Space(arc(12, 12, far, -45 - a, a - 45), arc(x, y, near, 135 - b, 135 + b)),
    )
