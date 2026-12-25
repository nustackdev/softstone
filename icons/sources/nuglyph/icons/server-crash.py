"""The two units of server, and a bolt that strikes through both. Its arms are as high as the gap between the units, so
filled it is white and opens out of the gap: a solid one in a white rim closed at 16."""
from nuglyph.parts import *

LUCIDE = 'server-crash'
CATEGORY = 'code'
TAGS = 'down, error, failure, outage, host'
STATUS = 'draft'


def draw():
    x, y = 13.6, 12
    half = [(x + 2.6, y - 7.9, .5), (x + 1.1, y - 1, .5), (x + 5, y - 1, .9)]
    bolt = half + turn(half, 180, x, y)
    for i in (5, 3, 2, 0):
        bolt = blunt(bolt, i, 3.3 if i in (0, 3) else 1.2, 1)
    mark = dot(x, y, ink=False)
    mark.points = bolt
    return Icon(
        body(box(1.5, 1.5, 22.5, 11, 3.6, 3.6, 2.4, 2.4)),
        body(box(1.5, 13, 22.5, 22.5, 2.4, 2.4, 3.6, 3.6)),
        dot(6.4, 6.25, 1.2),
        dot(6.4, 17.75, 1.2),
        opening(grow(bolt, 1.9)), mark,
    )
