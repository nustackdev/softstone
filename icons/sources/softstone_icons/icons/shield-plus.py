"""A plus in a shield, a little above its middle."""
from softstone_icons.parts import *

LUCIDE = 'shield-plus'
CATEGORY = 'status'
TAGS = 'security, add protection, health, medical'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(12, 23.4, 2.4), (3, 17.8, (8.2, 8.6)), (3, 4.6, 2), (7.6, 4.4, 3), (12, 1, 2.4)])),
        plus_mark(12, 11.6, 4),
    )
