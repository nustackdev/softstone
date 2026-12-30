"""A page with one line that rises."""
from softstone_icons.parts import *

LUCIDE = 'file-chart-line'
CATEGORY = 'files'
TAGS = 'report, graph, trend, analytics'
STATUS = 'approved'


def draw():
    return Icon(page(), line((7, 18.2), (10.4, 14.2, .8), (13.2, 16.8, .8), (17, 12.4)))
