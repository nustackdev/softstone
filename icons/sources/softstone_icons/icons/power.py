"""A true ring, open above, and a line in the gap."""
from softstone_icons.parts import *

LUCIDE = 'power'
CATEGORY = 'code'
TAGS = 'on, off, switch, shutdown, start'
STATUS = 'approved'
CURVE = 'power-off is a true ring, and the two are switched for each other'


def draw():
    return Icon(
        line(*wheel(12, 12.8, 9.2), closed=True), clear([(12, 12), (19.6, 1), (4.4, 1)]),
        line((12, 1.4), (12, 11.2), heavy=3), sign=True,
    )
