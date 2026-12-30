"""The ribbon of `bookmark` with an x in the middle of its body, above the notch."""
from softstone_icons.parts import *

LUCIDE = 'bookmark-x'
CATEGORY = 'writing'
TAGS = 'remove, delete, unsave, clear'
STATUS = 'approved'


def draw():
    ribbon = mirror([(12, 17.4, 2), (4.5, 23.6, 0), (4.5, 1.5, 5.8)])
    white = grow(ribbon, -LINE)
    return Icon(body(blunt(blunt(ribbon, 4, 1.4, 1.2), 1, 1.4, 1.2), white=white), x_mark(12, 9.6, 2.9))
