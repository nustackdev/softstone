"""Three rows that get shorter to the middle."""
from softstone_icons.parts import *

LUCIDE = 'list-filter'
CATEGORY = 'signs'
TAGS = 'sort, refine, narrow, funnel'
STATUS = 'approved'


def draw():
    return Icon([line((12 - half, y), (12 + half, y)) for y, half in ((5, 10), (12, 6.6), (19, 3.2))], sign=True)
