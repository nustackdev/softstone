"""A page with a minus in its lower right corner."""
from softstone_icons.parts import *

LUCIDE = 'file-minus-corner'
CATEGORY = 'files'
TAGS = 'remove page, delete document, less'
STATUS = 'approved'


def draw():
    return Icon(page(), badge('minus'))
