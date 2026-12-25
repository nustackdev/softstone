"""A track over a hill, down and round into a loop, on four posts."""
from nuglyph.parts import *

LUCIDE = 'roller-coaster'
CATEGORY = 'things'
TAGS = 'amusement park, ride, fun, thrill'
STATUS = 'draft'


def draw():
    return Icon(
        line((2.3, 22.4), (2.3, 2.3, (6, 4.4)), (10.4, 2.3, (3.6, 3)), (13, 12.3, (3.4, 3)), (21.7, 12.3, (4.6, 5)),
             (21.7, 2.8, (4.4, 4.4)), (15.4, 2.8), heavy=2.4),
        [line((x, y), (x, 22.4), heavy=2) for x, y in ((6.8, 2.6), (13.4, 12.3), (18, 12.3))], sign=True,
    )
