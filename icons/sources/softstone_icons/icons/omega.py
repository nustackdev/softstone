"""One line: two feet and a round that opens between them."""
from softstone_icons.parts import *

LUCIDE = 'omega'
CATEGORY = 'writing'
TAGS = 'ohm, resistance, greek, last'
STATUS = 'approved'


def draw():
    half = [(2.6, 20), (9.2, 20, 1), (3.6, 14.2, 3.4), (3.6, 3.2, (7.6, 8.4))]
    return Icon(line(*half, *mirror(half)[len(half):]), sign=True)
