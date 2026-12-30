"""A page with three bars that grow to the right."""
from softstone_icons.parts import *

LUCIDE = 'file-chart-column-increasing'
CATEGORY = 'files'
TAGS = 'report, growth, statistics, analytics'
STATUS = 'approved'


def draw():
    return Icon(page(), [line((x, top), (x, 19)) for x, top in ((8, 16), (12, 14), (16, 12))])
