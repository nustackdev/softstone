"""A ring that is open at the upper right. It is made to turn."""
from nuglyph.parts import *

LUCIDE = 'loader-circle'
CATEGORY = 'code'
TAGS = 'loading, wait, busy, progress, spinner'
STATUS = 'approved'
CURVE = 'it turns, a squircle wobbles'


def draw():
    return Icon(line(arc(12, 12, 9.6, 0, 285)), sign=True)
