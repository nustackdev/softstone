"""Three bars on one ground, the middle one is the tallest."""
from softstone_icons.parts import *

LUCIDE = 'chart-no-axes-column'
CATEGORY = 'media'
TAGS = 'bars, statistics, poll, signal'
STATUS = 'approved'


def draw():
    return Icon([line((x, y), (x, 22)) for x, y in ((4.5, 15), (12, 2), (19.5, 8.5))], sign=True)
