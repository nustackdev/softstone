"""Three rows, each with two short bits and a long line."""
from softstone_icons.parts import *

LUCIDE = 'logs'
CATEGORY = 'code'
TAGS = 'log, events, history, records, output'
STATUS = 'approved'


def draw():
    bits = (1.6, 4.6), (7.4, 10.4), (13.2, 22.4)
    return Icon([line((a, y), (b, y)) for y in (5, 12, 19) for a, b in bits], sign=True)
