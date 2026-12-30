"""The two axes of a chart, and a third one that goes back, dashed."""
from softstone_icons.parts import *

LUCIDE = 'axis-3d'
CATEGORY = 'layout'
TAGS = 'space, coordinates, x y z, depth'
STATUS = 'approved'
ALLOWED = {'thick': 'the three axes meet in one corner'}


def draw():
    dashes = [line((x, 24 - x), (x + 2.7, 21.3 - x)) for x in (9.6, 14.9)]
    return Icon(line((2.5, 2), (2.5, 21.5, 1), (22, 21.5)), line((2.5, 21.5), (7, 17)), dashes, sign=True)
