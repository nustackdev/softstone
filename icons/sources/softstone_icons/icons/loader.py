"""Eight equal spokes round an open middle."""
from softstone_icons.parts import *

LUCIDE = 'loader'
CATEGORY = 'code'
TAGS = 'loading, wait, busy, progress, spinner'
STATUS = 'approved'


def draw():
    return Icon([line(*turn([(12, 1.2), (12, 6)], 45 * k)) for k in range(8)], sign=True)
