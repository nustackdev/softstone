"""The open lock with the round keyhole of lock-keyhole."""
from softstone_icons.parts import *

LUCIDE = 'lock-keyhole-open'
CATEGORY = 'things'
TAGS = 'unlocked, public, access, key'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(3, 10.5, 21, 22.7, 2.4, 2.4, 5.8, 5.8)),
        line((8, 11.5), (8, 2.1, (5, 4)), (16, 2.1, (4, 5)), (16, 7), ink=True),
        dot(12, 16.6, 1.9),
    )
