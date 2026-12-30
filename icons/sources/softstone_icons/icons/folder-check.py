"""A folder with a check, without the white line."""
from softstone_icons.parts import *

LUCIDE = 'folder-check'
CATEGORY = 'files'
TAGS = 'done, approved, project finished'
STATUS = 'approved'


def draw():
    return Icon(folder(seams=False), check_mark(12, 13.4, 3.7))
