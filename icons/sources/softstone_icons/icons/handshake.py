"""Two hands that hold each other. The fingers lie across and end in one sweep, the thumb goes round."""
from softstone_icons.parts import *

LUCIDE = 'handshake'
CATEGORY = 'people'
TAGS = 'deal, agreement, partner, help, greeting'
STATUS = 'approved'


def slant(along, across):
    """a point of the fingers: how far along them to the lower right, how far across to the upper right"""
    s = math.sqrt(.5)
    return 12 + (along + across) * s, 12 + (along - across) * s


def draw():
    fingers = [(*slant(8.9, 1), 3), (*slant(5.6, -8.6), 2.4)]
    return Icon(
        body([(1.2, 3.4, 2.4), (9.6, 3.4, 1), (14.4, 1.9, 3), (18.6, 4, 1.6), (22.8, 3.4, 2), (22.8, 13.8, 2),
              *fingers, (1.2, 13.4, 2.4)]),
        line((10, 3.4), (6.1, 8.5, 2.4), (9.2, 11.6, 1.8), (13.4, 7, 1.6), slant(8, 4.4)),
        line(slant(1.4, .4), slant(7.9, .4), filled=(slant(1.4, 0), slant(9, 0)), heavy=1.6),
        line(slant(.4, -3.6), slant(6.6, -3.6), filled=(slant(.4, -4.1), slant(7.4, -4.1)), heavy=1.6),
    )
