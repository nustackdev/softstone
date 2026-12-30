"""Three strokes of a tally. They stand where `tally-5` has them, so a count grows without a jump."""
from softstone_icons.parts import *

LUCIDE = 'tally-3'
CATEGORY = 'signs'
TAGS = 'count, score, three, prison, marks'
STATUS = 'approved'


def draw():
    return Icon([line((x, 3.4), (x, 20.6)) for x in (5.1, 9.7, 14.3)], sign=True)
