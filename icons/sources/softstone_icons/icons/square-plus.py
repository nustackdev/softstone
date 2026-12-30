"""A plus in a plain sheet."""
from softstone_icons.parts import *

LUCIDE = 'square-plus'
CATEGORY = 'status'
TAGS = 'add, new, insert'
STATUS = 'approved'


def draw():
    return Icon(square(), plus_mark(r=4.6))
