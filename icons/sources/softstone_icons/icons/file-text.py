"""A page with two lines of text."""
from softstone_icons.parts import *

LUCIDE = 'file-text'
CATEGORY = 'files'
TAGS = 'document, page, note, article'
STATUS = 'approved'


def draw():
    return Icon(page(), line((7.4, 13.5), (16.6, 13.5)), line((7.4, 18), (12.6, 18)))
