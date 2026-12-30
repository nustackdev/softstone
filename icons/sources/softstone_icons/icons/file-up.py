"""A page with an arrow that points up, the one of file-down turned."""
from softstone_icons.parts import *

LUCIDE = 'file-up'
CATEGORY = 'files'
TAGS = 'upload, send, attach, document'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    return Icon(page(), arrow(270, y=15.9, long=6.6, wing=4.4, bend=1.2))
