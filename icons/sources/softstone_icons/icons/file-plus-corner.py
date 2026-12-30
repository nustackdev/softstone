"""A page with a plus in its lower right corner."""
from softstone_icons.parts import *

LUCIDE = 'file-plus-corner'
CATEGORY = 'files'
TAGS = 'new file, add page, create document'
STATUS = 'approved'


def draw():
    return Icon(page(), badge('plus'))
