"""Two true arcs, a large and a small one, a bite for the thumb and four paints."""
from softstone_icons.parts import *

LUCIDE = 'palette'
CATEGORY = 'things'
TAGS = 'colour, theme, paint, design'
STATUS = 'approved'
CURVE = 'its large and its small round run into each other, with our curve it has corners'


def draw():
    return Icon(
        body([
            arc(12, 12, 10.6, 88, 368), arc(18.34, 12.89, 4.2, 8, 90),    # the small one runs on from the large one
            (13.2, 17.09, (2.8, 2.4)), (15.5, 22.47, 1.8),
        ]),
        [dot(x, y, 1.4) for x, y in ((6.6, 12.2), (8.9, 7.6), (13.9, 6.8), (17.2, 10.4))],
    )
