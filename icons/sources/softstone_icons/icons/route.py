"""Two stops and the way between them, which turns twice."""
from softstone_icons.parts import *

LUCIDE = 'route'
CATEGORY = 'arrows'
TAGS = 'way, path, journey, directions, navigation'
STATUS = 'approved'


def draw():
    return Icon(
        line((5.2, 19.2), (21, 19.2, (4.4, 3.6)), (21, 12, (3.6, 4.4)), (3, 12, (4.4, 3.6)), (3, 4.8, (3.6, 4.4)),
             (18.8, 4.8)),
        [[clear(round_form(x, y, 2.6)), body(round_form(x, y, 3.6))] for x, y in ((5.2, 19.2), (18.8, 4.8))],
    )
