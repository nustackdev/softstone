"""A page with two angle brackets."""
from nuglyph.parts import *

LUCIDE = 'file-code'
CATEGORY = 'files'
TAGS = 'script, source, program'
STATUS = 'draft'


def draw():
    return Icon(page(), line((10, 12.6), (7.4, 15.4, .8), (10, 18.2)), line((14, 12.6), (16.6, 15.4, .8), (14, 18.2)))
