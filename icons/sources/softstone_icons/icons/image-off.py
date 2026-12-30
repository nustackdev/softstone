"""Off: the sun stands above the slash, or it would lie under it. One side of the hill goes with it."""
from softstone_icons.parts import *

LUCIDE = 'image-off'
CATEGORY = 'media'
TAGS = 'picture, photo, missing, broken, hidden'
STATUS = 'approved'


def draw():
    return Icon(square(), dot(16.4, 7.6, 1.9), line((9, 21.5), (13.6, 14)), slash())
