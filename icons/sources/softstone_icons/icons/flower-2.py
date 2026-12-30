"""The flower on a stem with two leaves."""
from softstone_icons.parts import *

LUCIDE = 'flower-2'
CATEGORY = 'things'
TAGS = 'plant, nature, bloom, garden, spring'
STATUS = 'approved'
ALLOWED = {'white': 'the leaves end narrow at the stem', 'thick': 'both leaves meet in the foot of the stem'}


def draw():
    edge = []
    for k in range(5):
        edge += turn([(12 - 3.4, 2.2, (1.3, 1.8)), (12, .7, 1.7), (12 + 3.4, 2.2, (1.8, 1.3)), (12 + 3.3, 4, .5)],
                     72 * k, 12, 8.5)
    leaf = [(1.2, 17, 1), (8.4, 16.4, (6, 4)), (12.4, 22.8, .4), (4, 23, (6.2, 4.4))]
    other = [(24 - x, y, b[::-1] if isinstance(b, tuple) else b) for x, y, b in leaf[::-1]]
    return Icon(line((12, 14.2), (12, 21.6), ink=True), body(leaf),
                body(other), body(edge), dot(12, 8.5, 1.35))
