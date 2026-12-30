"""A folder with the arrow of file-up."""
from softstone_icons.parts import *

LUCIDE = 'folder-up'
CATEGORY = 'files'
TAGS = 'upload folder, send, parent folder'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    return Icon(folder(seams=False), arrow(270, y=13.9, long=6.6, wing=4.4, bend=1.2))
