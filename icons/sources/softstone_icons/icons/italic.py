"""A leaning stem between two bars. The bars are what everyone knows, the I of softstone display has none."""
from softstone_icons.parts import *

LUCIDE = 'italic'
CATEGORY = 'writing'
TAGS = 'slanted, emphasis, oblique, format'
STATUS = 'approved'


def draw():
    return Icon(line((9.8, 4), (19.8, 4)), line((4.2, 20), (14.2, 20)), line((14.8, 4), (9.2, 20)), sign=True)
