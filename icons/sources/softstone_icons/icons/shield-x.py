"""An x in a shield. It stands in the middle of the box, a little higher it is a blot at 16."""
from softstone_icons.parts import *

LUCIDE = 'shield-x'
CATEGORY = 'status'
TAGS = 'security, blocked, denied, unsafe'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(12, 23.4, 2.4), (3, 17.8, (8.2, 8.6)), (3, 4.6, 2), (7.6, 4.4, 3), (12, 1, 2.4)])),
        x_mark(12, 12, 3.5),
    )
