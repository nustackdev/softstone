"""An arrow to the left whose line comes round from below."""
from softstone_icons.parts import *

LUCIDE = 'undo-2'
CATEGORY = 'arrows'
TAGS = 'back, revert, step back'
STATUS = 'approved'


def draw():
    return Icon(
        line((3.4, 8.5), (21, 8.5, (6.2, 6)), (21, 20.5, (6, 6.2)), (10.5, 20.5)),
        line((8.8, 2.7), (3, 8.5, 2.6), (8.8, 14.3)),
        sign=True,
    )
