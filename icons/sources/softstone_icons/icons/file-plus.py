"""A page with a plus."""
from softstone_icons.parts import *

LUCIDE = 'file-plus'
CATEGORY = 'files'
TAGS = 'new page, add document, create'
STATUS = 'approved'


def draw():
    return Icon(page(), plus_mark(12, 15.4, 3.6))
