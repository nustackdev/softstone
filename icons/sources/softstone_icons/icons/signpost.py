"""Two boards on one post, the upper one points to the right and the lower one to the left."""
from softstone_icons.parts import *

LUCIDE = 'signpost'
CATEGORY = 'things'
TAGS = 'direction, guide, way, navigation, crossroads'
STATUS = 'approved'


def draw():
    board = [(3.4, 3, 2.2), (17.4, 3, 1.8), (22.8, 6.5, 1.8), (17.4, 10, 1.8), (3.4, 10, 2.2)]
    return Icon(
        [line((12, a), (12, b), ink=True) for a, b in ((1.2, 4), (9, 13), (18, 22.8))],
        body(board), body([(24 - x, y + 9, r) for x, y, r in board[::-1]]),
    )
