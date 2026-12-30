"""A folder with a plus, without the white line."""
from softstone_icons.parts import *

LUCIDE = 'folder-plus'
CATEGORY = 'files'
TAGS = 'new folder, add project'
STATUS = 'approved'


def draw():
    return Icon(folder(seams=False), plus_mark(12, 13.6, 3.7))
