"""Two axes with a node at each end, and a third one that goes back."""
from softstone_icons.parts import *

LUCIDE = 'scale-3d'
CATEGORY = 'layout'
TAGS = 'resize, space, transform, axes'
STATUS = 'approved'
ALLOWED = {'thick': 'the three axes meet in one corner'}


def draw():
    nodes = (4.9, 4.9), (19.1, 19.1)
    return Icon(
        line(nodes[0], (4.9, 19.1, 1), nodes[1]), line((4.9, 19.1), (14, 10)),
        [[clear(round_form(x, y, 2.6)), body(round_form(x, y, 3.6))] for x, y in nodes],
    )
