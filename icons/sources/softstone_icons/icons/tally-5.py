"""Four strokes of a tally and one across: a full hand."""
from softstone_icons.parts import *

LUCIDE = 'tally-5'
CATEGORY = 'signs'
TAGS = 'count, score, five, prison, marks'
STATUS = 'approved'


def draw():
    return Icon([line((x, 3.4), (x, 20.6)) for x in (5.1, 9.7, 14.3, 18.9)],
                line((1.6, 18), (22.4, 6), heavy=2.4), sign=True)
