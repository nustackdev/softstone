"""Three bars on one ground, each lower than the one before."""
from softstone_icons.parts import *

LUCIDE = 'chart-no-axes-column-decreasing'
CATEGORY = 'media'
TAGS = 'bars, statistics, falling, signal'
STATUS = 'approved'


def draw():
    return Icon([line((x, y), (x, 22)) for x, y in ((4.5, 2), (12, 8.5), (19.5, 15))], sign=True)
