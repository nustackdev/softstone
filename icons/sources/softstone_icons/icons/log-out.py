"""An arrow that leaves by the open side of a door frame."""
from softstone_icons.parts import *

LUCIDE = 'log-out'
CATEGORY = 'arrows'
TAGS = 'sign out, exit, leave, quit'
STATUS = 'approved'


def draw():
    frame = line((10, 2.5), (2.5, 2.5, 4.5), (2.5, 21.5, 4.5), (10, 21.5))
    return Icon(frame, arrow(0, x=14.9, long=14, wing=5), sign=True)
