"""The pennant of flag-triangle-right, mirrored."""
from softstone_icons.parts import *

LUCIDE = 'flag-triangle-left'
CATEGORY = 'things'
TAGS = 'pennant, golf, mark, start'
STATUS = 'approved'


def draw():
    return Icon(body([(20, 17.4, .4), (1.2, 9, 3.2), (20, .6, 2.4)]), line((19, 3), (19, 22.8), ink=True))
