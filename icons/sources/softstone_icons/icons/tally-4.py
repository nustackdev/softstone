"""Four strokes of a tally. All five tallies share their places, so a count grows without a jump."""
from softstone_icons.parts import *

LUCIDE = 'tally-4'
CATEGORY = 'signs'
TAGS = 'count, score, four, prison, marks'
STATUS = 'approved'


def draw():
    return Icon([line((x, 3.4), (x, 20.6)) for x in (5.1, 9.7, 14.3, 18.9)], sign=True)
