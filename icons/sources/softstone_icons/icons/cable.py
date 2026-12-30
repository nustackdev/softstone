"""Two plugs, one up and one down, and the cord between them, which turns twice."""
from softstone_icons.parts import *

LUCIDE = 'cable'
CATEGORY = 'code'
TAGS = 'wire, connect, cord, plug, connection'
STATUS = 'approved'


def draw():
    plug = box(1.3, 3.8, 9.3, 11.2, .8, .8, 3, 3)
    prongs = [[(x, 1.2), (x, 4.8)] for x in (3.5, 7.1)]
    return Icon(
        line((5.3, 10.4), (5.3, 21.4, 3.3), (12, 21.4, 3.3), (12, 2.6, 3.3), (18.7, 2.6, 3.3), (18.7, 13.6)),
        body(plug), body(turn(plug, 180)),
        [[line(*p, ink=True), line(*turn(p, 180), ink=True)] for p in prongs],
    )
