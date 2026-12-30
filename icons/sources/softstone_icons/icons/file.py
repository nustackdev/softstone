"""A page with a fold and nothing on it."""
from softstone_icons.parts import *

LUCIDE = 'file'
CATEGORY = 'files'
TAGS = 'document, page, blank, new'
STATUS = 'approved'


def draw():
    return Icon(page())
