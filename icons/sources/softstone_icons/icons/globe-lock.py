"""The globe with the lock of message-square-lock over its lower right corner."""
from softstone_icons.parts import *

LUCIDE = 'globe-lock'
CATEGORY = 'things'
TAGS = 'private network, vpn, secure web, https'
STATUS = 'approved'
CURVE = 'a globe is a ball, with our curve it is a window or a screen'
ALLOWED = {'white': 'round lines that meet the rim near the pole end in a wedge, as on every globe'}


def draw():
    return Icon(
        body(wheel(12, 12, 10.5)), line((1.5, 12), (22.5, 12), heavy=2),
        line(arc(19.5, 12, 12.5, 125, 235), filled=[arc(19.5, 12, 12.5, 142, 218)]),
        line(arc(4.5, 12, 12.5, -55, 55), filled=[arc(4.5, 12, 12.5, -38, 38)]),
        clear(box(11.5, 10.7, 27, 27, 1.2, 0, 0, 0)),
        body(box(13.4, 16.3, 22.6, 22.6, 1.6, 1.6, 2.4, 2.4)),
        line((15.7, 16.8), (15.7, 13.2, (2.4, 2.2)), (20.3, 13.2, (2.2, 2.4)), (20.3, 16.8), ink=True),
    )
