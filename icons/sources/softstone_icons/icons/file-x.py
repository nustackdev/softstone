"""A page with an x."""
from softstone_icons.parts import *

LUCIDE = 'file-x'
CATEGORY = 'files'
TAGS = 'delete document, remove page, error, broken'
STATUS = 'approved'


def draw():
    return Icon(page(), x_mark(12, 15.6, 3))
