"""Two ends of a link and the bar that reaches into both."""
from softstone_icons.parts import *

LUCIDE = 'link-2'
CATEGORY = 'writing'
TAGS = 'url, chain, connect, hyperlink'
STATUS = 'approved'


def draw():
    half = [(9.9, 17), (2.4, 17, (6.4, 5)), (2.4, 7, (5, 6.4)), (9.9, 7)]
    return Icon(line(*half), line(*turn(half, 180)), line((7, 12), (17, 12)), sign=True)
