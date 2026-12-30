"""A pennant that points to the right, on its pole."""
from softstone_icons.parts import *

LUCIDE = 'flag-triangle-right'
CATEGORY = 'things'
TAGS = 'pennant, golf, mark, start'
STATUS = 'approved'


def draw():
    return Icon(body([(4, .6, 2.4), (22.8, 9, 3.2), (4, 17.4, .4)]), line((5, 3), (5, 22.8), ink=True))
