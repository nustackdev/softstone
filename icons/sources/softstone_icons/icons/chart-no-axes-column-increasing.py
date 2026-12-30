"""Three bars on one ground, each higher than the one before."""
from softstone_icons.parts import *

LUCIDE = 'chart-no-axes-column-increasing'
CATEGORY = 'media'
TAGS = 'bars, statistics, rising, signal, level'
STATUS = 'approved'


def draw():
    return Icon([line((x, y), (x, 22)) for x, y in ((4.5, 15), (12, 8.5), (19.5, 2))], sign=True)
