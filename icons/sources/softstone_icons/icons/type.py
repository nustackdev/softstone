"""The T of softstone display: firm, no feet."""
from softstone_icons.parts import *

LUCIDE = 'type'
CATEGORY = 'writing'
TAGS = 'text, font, letter, typography'
STATUS = 'approved'


def draw():
    return Icon(line((3, 4), (21, 4)), line((12, 4), (12, 21)), sign=True)
