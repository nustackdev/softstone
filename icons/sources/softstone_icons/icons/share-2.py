"""One node that reaches two others. The lines are steep enough to enter each node at its corner, without a dent."""
from softstone_icons.parts import *

LUCIDE = 'share-2'
CATEGORY = 'code'
TAGS = 'send, link, connect, social'
STATUS = 'approved'


def draw():
    r = 3.6
    nodes = (6.8, 12), (16.8, 4.8), (16.8, 19.2)
    return Icon(
        [line(nodes[0], n) for n in nodes[1:]],
        [[clear(round_form(x, y, r - 1)), body(round_form(x, y, r))] for x, y in nodes],
    )
