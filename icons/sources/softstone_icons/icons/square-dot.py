"""One large dot in a plain sheet, the dot of `circle-dot`."""
from softstone_icons.parts import *

LUCIDE = 'square-dot'
CATEGORY = 'status'
TAGS = 'radio, selected, record, point'
STATUS = 'approved'


def draw():
    return Icon(square(), dot(12, 12, 2.4))
