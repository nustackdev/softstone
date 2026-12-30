"""Off: webhook struck through. The hook at the lower left and one arm lean on the slash. Behind it, with white between,
the two other hooks go on. The arm that would run along the slash goes, and so does the node under it."""
from softstone_icons.parts import *

LUCIDE = 'webhook-off'
CATEGORY = 'code'
TAGS = 'no callback, disconnected, disabled, integration'
STATUS = 'approved'
CURVE = 'a hook turns nearly all the way round its node'


def draw():
    left, right, y, r = 6.6, 17.4, 16.8, 4.4        # as in webhook, but the upper hook a little off the slash
    return Icon(
        line((right, y), (left + 6.1, y, 1.9), arc(left, y, r, 42, 195), heavy=2.2),
        line((left, y), (10.3, 10.3), heavy=2.2), dot(left, y, 1.6),
        clear([(0, 0), (24, 24), (26, 22), (2, -2)]),
        line(arc(12.9, 6.6, r, 206, 315), heavy=2.2), dot(12.9, 6.6, 1.6), line(arc(right, y, r, 282, 360), heavy=2.2),
        line((2.6, 2.6), (21.4, 21.4), heavy=2.4), sign=True,
    )
