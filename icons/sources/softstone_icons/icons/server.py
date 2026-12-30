"""Two units of a rack, each with its light.
The units are low, so their corners are smaller than FIRM."""
from softstone_icons.parts import *

LUCIDE = 'server'
CATEGORY = 'code'
TAGS = 'host, machine, backend, rack'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 1.5, 22.5, 11, 3.6, 3.6, 2.4, 2.4)),
        body(box(1.5, 13, 22.5, 22.5, 2.4, 2.4, 3.6, 3.6)),
        dot(6.4, 6.25, 1.2),
        dot(6.4, 17.75, 1.2),
    )
