"""The H of softstone display. Its bar lies a little above the middle, where it looks centred."""
from softstone_icons.parts import *

LUCIDE = 'heading'
CATEGORY = 'writing'
TAGS = 'title, headline, h, section'
STATUS = 'approved'


def draw():
    return Icon(line((5.5, 3), (5.5, 21)), line((18.5, 3), (18.5, 21)), line((5.5, 11.5), (18.5, 11.5)), sign=True)
