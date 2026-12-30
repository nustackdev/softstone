"""A page with a check in its lower right corner."""
from softstone_icons.parts import *

LUCIDE = 'file-check-corner'
CATEGORY = 'files'
TAGS = 'done, approved, accepted, reviewed document'
STATUS = 'approved'


def draw():
    return Icon(page(), badge('check'))
