"""A page with a check."""
from nuglyph.parts import *

LUCIDE = 'file-check'
CATEGORY = 'files'
TAGS = 'done, approved, accepted, reviewed document'
STATUS = 'approved'


def draw():
    return Icon(page(), check_mark(12, 15.4, 3.7))
