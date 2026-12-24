"""Two units of a rack, each with its light."""
from nuglyph.parts import *

LUCIDE = 'server'
CATEGORY = 'code'
TAGS = 'host, machine, backend, rack'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 1.5, 22.5, 11, FIRM, FIRM, 2, 2)),
        body(box(1.5, 13, 22.5, 22.5, 2, 2, 3.2, 3.2)),
        dot(6.4, 6.25, 1.2),
        dot(6.4, 17.75, 1.2),
    )
