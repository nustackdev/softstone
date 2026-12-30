"""Three full rows of text."""
from softstone_icons.parts import *

LUCIDE = 'text-align-justify'
CATEGORY = 'writing'
TAGS = 'justified, paragraph, block text, align both'
STATUS = 'approved'


def draw():
    return Icon([line((2.5, y), (21.5, y)) for y in (5, 12, 19)], sign=True)
