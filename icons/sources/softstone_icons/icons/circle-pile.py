"""Six round things in a pile: one, two, three."""
from softstone_icons.parts import *

LUCIDE = 'circle-pile'
CATEGORY = 'status'
TAGS = 'stack, balls, heap, pyramid, amount'
STATUS = 'approved'


def draw():
    rows = ((4.6, (12,)), (12, (8.05, 15.95)), (19.4, (4.1, 12, 19.9)))
    return Icon([body(round_form(x, y, 3)) for y, row in rows for x in row])
