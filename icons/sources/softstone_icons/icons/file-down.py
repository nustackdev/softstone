"""A page with an arrow that points down. Its arms are long, so white stays between them and the shaft."""
from softstone_icons.parts import *

LUCIDE = 'file-down'
CATEGORY = 'files'
TAGS = 'download, save, get, document'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    return Icon(page(), arrow(90, y=15.1, long=6.6, wing=4.4, bend=1.2))
