"""A page with an x in its lower right corner."""
from softstone_icons.parts import *

LUCIDE = 'file-x-corner'
CATEGORY = 'files'
TAGS = 'delete document, remove page, error, broken'
STATUS = 'approved'


def draw():
    return Icon(page(), badge('x'))
