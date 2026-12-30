"""A socket with its notch below and four contacts."""
from softstone_icons.parts import *

LUCIDE = 'ethernet-port'
CATEGORY = 'code'
TAGS = 'lan, network, socket, wired, rj45'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(8, 21.5, 1.8), (5.8, 17.5, 1.2), (1.5, 17.5, 3.4), (1.5, 3, FIRM)])),
        [line((x, 7), (x, 11)) for x in (6.3, 10.1, 13.9, 17.7)],
    )
