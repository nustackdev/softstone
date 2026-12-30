"""Off: the droplet, struck through. The lower part leans on the slash, the white runs along its upper side only."""
from softstone_icons.parts import *

LUCIDE = 'droplet-off'
CATEGORY = 'things'
TAGS = 'no water, dry, waterproof, no ink'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(6.7, 23, (5.3, 5.1)), (2.1, 14, (4.9, 8.2)), (12, -.1, 3.4)])),
        clear([(0, 0), (24, 24), (25.9, 22.1), (1.9, -1.9)]),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
