"""Two tracks and the arrow that runs both ways between them."""
from softstone_icons.parts import *

LUCIDE = 'rail-symbol'
CATEGORY = 'things'
TAGS = 'train, railway, station, british rail'
STATUS = 'approved'
ALLOWED = {'thick': 'the arrow turns on the track, three lines meet there'}


def draw():
    return Icon(
        line((2.5, 9), (21.5, 9)), line((2.5, 15), (21.5, 15)),
        line((8, 2.7), (15.4, 9, .8), (8.6, 15, .8), (16, 21.3)),
        sign=True)
