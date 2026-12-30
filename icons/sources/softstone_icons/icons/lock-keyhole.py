"""The lock with a round keyhole."""
from softstone_icons.parts import *

LUCIDE = 'lock-keyhole'
CATEGORY = 'things'
TAGS = 'private, secure, closed, key, password'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(3, 10.5, 21, 22.7, 2.4, 2.4, 5.8, 5.8)),
        line((8, 11.5), (8, 2.1, (5, 4)), (16, 2.1, (4, 5)), (16, 11.5), ink=True),
        dot(12, 16.6, 1.9),
    )
