"""An arrow that goes in at the open side of a door frame."""
from softstone_icons.parts import *

LUCIDE = 'log-in'
CATEGORY = 'arrows'
TAGS = 'sign in, enter, account, open'
STATUS = 'approved'


def draw():
    frame = line((14, 2.5), (21.5, 2.5, 4.5), (21.5, 21.5, 4.5), (14, 21.5))
    return Icon(frame, arrow(0, x=8.6, long=14, wing=5), sign=True)
