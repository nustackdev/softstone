"""A page with three bars, the tallest in the middle."""
from softstone_icons.parts import *

LUCIDE = 'file-chart-column'
CATEGORY = 'files'
TAGS = 'report, bars, statistics, analytics'
STATUS = 'approved'


def draw():
    return Icon(page(), [line((x, top), (x, 19)) for x, top in ((8, 15.4), (12, 12), (16, 13.8))])
