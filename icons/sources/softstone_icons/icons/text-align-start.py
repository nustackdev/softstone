"""Three rows of text that share their left edge."""
from softstone_icons.parts import *

LUCIDE = 'text-align-start'
CATEGORY = 'writing'
TAGS = 'align left, paragraph, ragged right'
STATUS = 'approved'


def draw():
    return Icon(line((2.5, 5), (21.5, 5)), line((2.5, 12), (13.5, 12)), line((2.5, 19), (17.5, 19)), sign=True)
