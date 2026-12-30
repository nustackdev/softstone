"""A low socket, narrower below, with the bar of its contacts."""
from softstone_icons.parts import *

LUCIDE = 'hdmi-port'
CATEGORY = 'code'
TAGS = 'socket, display, video, monitor, connector'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(6.4, 18, 1.6), (4.4, 14.6, 1.2), (1.5, 14.6, 2), (1.5, 6, 3.4)])),
        line((6.6, 11), (17.4, 11)),
    )
