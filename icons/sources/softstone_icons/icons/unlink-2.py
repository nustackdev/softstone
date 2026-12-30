"""The two ends of `link-2`, pulled apart, without the bar."""
from softstone_icons.parts import *

LUCIDE = 'unlink-2'
CATEGORY = 'writing'
TAGS = 'broken link, disconnect, detach, remove url'
STATUS = 'approved'


def draw():
    half = [(9.6, 17), (2.4, 17, (6.4, 5)), (2.4, 7, (5, 6.4)), (9.6, 7)]
    return Icon(line(*half), line(*turn(half, 180)), sign=True)
