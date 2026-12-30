"""The ring of squircle in eight dashes, all 5.5 long on their middle. Every end is square to its dash."""
from softstone_icons.parts import *

LUCIDE = 'squircle-dashed'
CATEGORY = 'status'
TAGS = 'draft, pending, loading, not started, round'
STATUS = 'approved'


def draw():
    # a gap has one edge square to the straight dash and one square to the ring where the bent dash ends
    upper = [(17.2, 8.1), (24.3, 5.7), (24.3, 9.25), (17.2, 9.25)]
    lower = [(x, 24 - y) for x, y in reversed(upper)]
    return Icon(
        line(*round_form(12, 12, 9.5), closed=True),
        [(clear(turn(upper, 90 * k)), clear(turn(lower, 90 * k))) for k in range(4)],
        sign=True,
    )
