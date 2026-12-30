"""A tilted block with a band, on the ground it has cleaned."""
from softstone_icons.parts import *

LUCIDE = 'eraser'
CATEGORY = 'writing'
TAGS = 'rubber, clear, delete, wipe'
STATUS = 'approved'


def draw():
    def tilted(points):
        return turn(move(points, 11.2, 11), -45, 11.2, 11)

    return Icon(
        body(tilted(box(-9.2, -6.2, 9.2, 6.2, 3))),
        line(*tilted([(-2.8, -6.2), (-2.8, 6.2)])),
        line((8.1, 20), (22.4, 20), ink=True),
    )
