"""A folder with the arrow of file-down."""
from softstone_icons.parts import *

LUCIDE = 'folder-down'
CATEGORY = 'files'
TAGS = 'download folder, save, get'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    return Icon(folder(seams=False), arrow(90, y=13.3, long=6.6, wing=4.4, bend=1.2))
