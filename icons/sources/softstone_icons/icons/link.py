"""Two links of a chain that hook into each other."""
from softstone_icons.parts import *

LUCIDE = 'link'
CATEGORY = 'writing'
TAGS = 'url, chain, connect, hyperlink'
STATUS = 'approved'


def draw():
    half = [(-2.3, -.8), (-2.3, 4.4, 4), (10.7, 4.4, (6.4, 4.4)), (10.7, -4.4, (4.4, 5.6)), (5.4, -4.4)]
    half = turn(move(half, 12, 12), -45)
    return Icon(line(*half), line(*turn(half, 180)), sign=True)
