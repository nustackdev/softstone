"""A line across a true circle, with a node at each end."""
from softstone_icons.parts import *

LUCIDE = 'diameter'
CATEGORY = 'things'
TAGS = 'circle, width, size, geometry, measure'
STATUS = 'approved'
CURVE = 'a diameter belongs to a circle, with our curve the line is a diagonal between two corners'


def draw():
    a, b = 4.9, 19.1
    nodes = [wheel(at, at, 3.4) for at in (a, b)]
    return Icon(
        line(*wheel(12, 12, 9.6), closed=True), line((a, a), (b, b)),
        [[clear(n), body(n)] for n in nodes],
    )
