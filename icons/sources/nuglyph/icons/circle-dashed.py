"""The ring of circle in eight equal dashes. Every end lies on a ray from the middle, so it is square to the ring."""
from nuglyph.icon import disc
from nuglyph.parts import *

LUCIDE = 'circle-dashed'
CATEGORY = 'status'
TAGS = 'draft, pending, loading, not started'
STATUS = 'approved'
ALLOWED = {'circle': 'the icon is the shape it is named after, dashed'}


def draw():
    half = math.tan(math.radians(7.5))      # a gap takes 15 degrees of 45
    gap = [(12 - 14 * half, -2), (12 + 14 * half, -2), (12 + 5 * half, 7), (12 - 5 * half, 7)]
    return Icon(
        disc(12, 12, 10.75, hollow=True),
        [clear(turn(gap, 45 * k + 22.5)) for k in range(8)],
        sign=True,
    )
