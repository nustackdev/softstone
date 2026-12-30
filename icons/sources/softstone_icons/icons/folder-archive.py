"""A folder with the box of `file-archive` on it: a lid that stands out and a low body."""
from softstone_icons.parts import *

LUCIDE = 'folder-archive'
CATEGORY = 'files'
TAGS = 'zip, compressed, packed, backup'
STATUS = 'approved'


def draw():
    lid = dot(12, 11.2)
    lid.points = box(6.5, 10.2, 17.5, 12.2, .8, .8, .4, .4)
    return Icon(folder(seams=False), line((8.8, 11.6), (8.8, 16.2, .1), (15.2, 16.2, .1), (15.2, 11.6)), lid)
