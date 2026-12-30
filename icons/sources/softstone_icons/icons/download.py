"""An arrow that comes down into a tray."""
from softstone_icons.parts import *

LUCIDE = 'download'
CATEGORY = 'arrows'
TAGS = 'save, get, import'
STATUS = 'approved'


def draw():
    return Icon(
        line((2.5, 15), (2.5, 21.5, 5), (21.5, 21.5, 5), (21.5, 15)),
        arrow(90, y=8.7, long=15, wing=5.6),
        sign=True,
    )
