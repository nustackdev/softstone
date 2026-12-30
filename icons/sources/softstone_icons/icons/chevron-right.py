"""Two arms and a bend."""
from softstone_icons.parts import *

LUCIDE = 'chevron-right'
CATEGORY = 'signs'
TAGS = 'expand, next, forward, breadcrumb'
STATUS = 'approved'


def draw():
    return Icon(chevron(x=12.4), sign=True)
