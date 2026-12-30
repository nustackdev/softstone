"""A folder with a minus, without the white line."""
from nuglyph.parts import *

LUCIDE = 'folder-minus'
CATEGORY = 'files'
TAGS = 'remove folder, delete project, less'
STATUS = 'approved'


def draw():
    return Icon(folder(seams=False), minus_mark(12, 13.6, 3.7))
