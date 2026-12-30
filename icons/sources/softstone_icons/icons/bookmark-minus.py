"""The ribbon of `bookmark` with a minus in the middle of its body, above the notch."""
from softstone_icons.parts import *

LUCIDE = 'bookmark-minus'
CATEGORY = 'writing'
TAGS = 'remove, unsave, delete, favourite'
STATUS = 'approved'


def draw():
    ribbon = mirror([(12, 17.4, 2), (4.5, 23.6, 0), (4.5, 1.5, 5.8)])
    white = grow(ribbon, -LINE)
    return Icon(body(blunt(blunt(ribbon, 4, 1.4, 1.2), 1, 1.4, 1.2), white=white), minus_mark(12, 9.6, 3.4))
