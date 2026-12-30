"""An arrow that rises out of a box. The box is narrow and its sides are high: the tray of upload is flat and wide."""
from softstone_icons.parts import *

LUCIDE = 'share'
CATEGORY = 'code'
TAGS = 'send, export, publish, social'
STATUS = 'approved'


def draw():
    return Icon(
        line((4, 10.6), (4, 21.5, 5), (20, 21.5, 5), (20, 10.6)),
        arrow(270, y=8.9, long=14.4, wing=5.2),
        sign=True,
    )
