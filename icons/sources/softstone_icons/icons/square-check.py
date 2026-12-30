"""A check in a plain sheet."""
from softstone_icons.parts import *

LUCIDE = 'square-check'
CATEGORY = 'status'
TAGS = 'done, checkbox, selected, task'
STATUS = 'approved'


def draw():
    return Icon(square(), check_mark(r=4.6))
