"""A folder with an x, without the white line."""
from softstone_icons.parts import *

LUCIDE = 'folder-x'
CATEGORY = 'files'
TAGS = 'delete folder, remove project'
STATUS = 'approved'


def draw():
    return Icon(folder(seams=False), x_mark(12, 13.6, 3))
