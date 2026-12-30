"""Three rows of text that share their right edge."""
from softstone_icons.parts import *

LUCIDE = 'text-align-end'
CATEGORY = 'writing'
TAGS = 'align right, paragraph, ragged left'
STATUS = 'approved'


def draw():
    return Icon(line((2.5, 5), (21.5, 5)), line((10.5, 12), (21.5, 12)), line((6.5, 19), (21.5, 19)), sign=True)
