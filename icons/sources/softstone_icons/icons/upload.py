"""An arrow that rises out of a tray."""
from softstone_icons.parts import *

LUCIDE = 'upload'
CATEGORY = 'arrows'
TAGS = 'send, publish, share, export'
STATUS = 'approved'


def draw():
    return Icon(
        line((2.5, 15), (2.5, 21.5, 5), (21.5, 21.5, 5), (21.5, 15)),
        arrow(270, y=9.1, long=14.8, wing=5.6),
        sign=True,
    )
