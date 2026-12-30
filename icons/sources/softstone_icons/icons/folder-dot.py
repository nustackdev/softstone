"""A folder with the large dot of `square-dot`."""
from softstone_icons.parts import *

LUCIDE = 'folder-dot'
CATEGORY = 'files'
TAGS = 'current folder, active, changed, marked'
STATUS = 'approved'


def draw():
    return Icon(folder(seams=False), dot(12, 13.6, 2.4))
