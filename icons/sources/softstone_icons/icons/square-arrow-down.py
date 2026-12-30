"""A small arrow in a plain sheet, the arrow of `circle-arrow-right` turned."""
from softstone_icons.parts import *

LUCIDE = 'square-arrow-down'
CATEGORY = 'status'
TAGS = 'download, bottom, get, scroll down'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    return Icon(square(), arrow(90, 12, 12, 9.8, 4.4, 1.5))
