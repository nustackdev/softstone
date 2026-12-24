"""Two bends that chase each other."""
from nuglyph.parts import *

LUCIDE = 'refresh-cw'
CATEGORY = 'arrows'
TAGS = 'reload, sync, update, again'
STATUS = 'draft'
ALLOWED = {'thick': 'the bend and both lines of the head meet in one corner'}


def draw():
    half = [
        line((2.5, 11), (2.5, 2.8, (7.6, 7.6)), (15.4, 2.8, (3, 4)), (21.4, 8.8)),
        line((21.4, 3), (21.4, 8.8, .8), (15.6, 8.8)),
    ]
    return Icon(half, [line(*turn(p.points, 180)) for p in half], sign=True)
