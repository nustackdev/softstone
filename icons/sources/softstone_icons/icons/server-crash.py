"""The two units of server, and a solid bolt that strikes through both, with white all round it."""
from softstone_icons.parts import *

LUCIDE = 'server-crash'
CATEGORY = 'code'
TAGS = 'down, error, failure, outage, host'
STATUS = 'approved'


def draw():
    x, y = 14.2, 12
    half = [(x + 2.6, y - 9.4, .5), (x + 1.2, y - 1.6, .5), (x + 5.4, y - 1.6, .9)]
    bolt = half + turn(half, 180, x, y)
    for i in (5, 3, 2, 0):
        bolt = blunt(bolt, i, 3.3 if i in (0, 3) else 1.2, 1)
    mark = dot(x, y, ink=True)
    mark.points = bolt
    return Icon(
        body(box(1.5, 1.5, 22.5, 11, 3.6, 3.6, 2.4, 2.4)),
        body(box(1.5, 13, 22.5, 22.5, 2.4, 2.4, 3.6, 3.6)),
        dot(6.4, 6.25, 1.2), dot(6.4, 17.75, 1.2),
        opening(box(8.6, 8, 20.2, 16, 0)), clear(grow(bolt, 1.9)), mark,
    )
