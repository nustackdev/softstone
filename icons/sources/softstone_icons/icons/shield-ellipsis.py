"""Three dots in a shield. They are a little smaller than in circle-ellipsis: the shield is narrower."""
from softstone_icons.parts import *

LUCIDE = 'shield-ellipsis'
CATEGORY = 'status'
TAGS = 'security, pending, more, checking'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(12, 23.4, 2.4), (3, 17.8, (8.2, 8.6)), (3, 4.6, 2), (7.6, 4.4, 3), (12, 1, 2.4)])),
        [dot(x, 11.6, 1.25) for x in (7.85, 12, 16.15)],
    )
