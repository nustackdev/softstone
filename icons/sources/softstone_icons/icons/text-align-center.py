"""Three rows of text around one middle, the short one between the others."""
from softstone_icons.parts import *

LUCIDE = 'text-align-center'
CATEGORY = 'writing'
TAGS = 'align middle, paragraph, centred'
STATUS = 'approved'


def draw():
    return Icon(line((2.5, 5), (21.5, 5)), line((6.5, 12), (17.5, 12)), line((4.5, 19), (19.5, 19)), sign=True)
