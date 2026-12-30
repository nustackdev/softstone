"""Two chevrons, back to back."""
from softstone_icons.parts import *

LUCIDE = 'code'
CATEGORY = 'code'
TAGS = 'source, program, developer, html'
STATUS = 'approved'


def draw():
    return Icon(chevron(180, 5, 12, 6.4, 13, 2.6), chevron(0, 19, 12, 6.4, 13, 2.6), sign=True)
