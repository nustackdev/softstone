"""One stroke of a tally. It stands where `tally-5` has them, so a count grows without a jump."""
from softstone_icons.parts import *

LUCIDE = 'tally-1'
CATEGORY = 'signs'
TAGS = 'count, score, one, prison, marks'
STATUS = 'approved'


def draw():
    return Icon(line((5.1, 3.4), (5.1, 20.6)), sign=True)
