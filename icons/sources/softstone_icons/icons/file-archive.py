"""A page with the box of `archive` on it: a lid that stands out and a low body."""
from softstone_icons.parts import *

LUCIDE = 'file-archive'
CATEGORY = 'files'
TAGS = 'zip, compressed, package, document'
STATUS = 'approved'


def draw():
    lid = dot(12, 13.2)
    lid.points = box(6.5, 12.2, 17.5, 14.2, .8, .8, .4, .4)
    return Icon(page(), line((8.8, 13.6), (8.8, 18.2, .1), (15.2, 18.2, .1), (15.2, 13.6)), lid)
