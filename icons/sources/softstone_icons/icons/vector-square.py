"""Four square nodes, joined by lines that bow out a little."""
from softstone_icons.parts import *

LUCIDE = 'vector-square'
CATEGORY = 'layout'
TAGS = 'path, bezier, edit shape, transform'
STATUS = 'approved'


def draw():
    side = line((4.9, 6), (3.3, 12, 5), (4.9, 18))
    node = box(1.4, 1.4, 8, 8, 1.8)
    return Icon(
        [line(*turn(side.points, 90 * k)) for k in range(4)],
        [[clear(grow(turn(node, 90 * k), -1)), body(turn(node, 90 * k))] for k in range(4)],
    )
