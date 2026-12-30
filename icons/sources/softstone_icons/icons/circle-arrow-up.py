"""A small arrow in a round body, `circle-arrow-right` turned."""
from softstone_icons.parts import *

LUCIDE = 'circle-arrow-up'
CATEGORY = 'status'
TAGS = 'upload, top, send, scroll up'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    return Icon(circle(), arrow(270, 12, 12, 9.8, 4.4, 1.5))
