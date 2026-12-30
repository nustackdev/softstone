"""Three bars under a line that climbs. Five bars would close when filled."""
from softstone_icons.parts import *

LUCIDE = 'chart-no-axes-combined'
CATEGORY = 'media'
TAGS = 'bars, line, statistics, trend, mixed'
STATUS = 'approved'


def draw():
    way = line((2, 12), (7.4, 6.4, 1.6), (12.4, 11, 1.6), (22, 2.2))
    return Icon(way, [line((x, y), (x, 22)) for x, y in ((4, 15.2), (12, 14.4), (20, 9))], sign=True)
