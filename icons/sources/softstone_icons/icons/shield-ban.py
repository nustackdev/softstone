"""A bar across a shield, falling to the right as in ban."""
from softstone_icons.parts import *

LUCIDE = 'shield-ban'
CATEGORY = 'status'
TAGS = 'blocked, forbidden, firewall, deny'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(12, 23.4, 2.4), (3, 17.8, (8.2, 8.6)), (3, 4.6, 2), (7.6, 4.4, 3), (12, 1, 2.4)])),
        line((4, 8.8), (17.4, 18.6)),
    )
