"""Off: as in lucide the lower half leans on the slash, the white runs along its other side only."""
from softstone_icons.parts import *

LUCIDE = 'shield-off'
CATEGORY = 'status'
TAGS = 'security, unprotected, disabled, insecure'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(12, 23.4, 2.4), (3, 17.8, (8.2, 8.6)), (3, 4.6, 2), (7.6, 4.4, 3), (12, 1, 2.4)])),
        clear([(0, 0), (24, 24), (27.1, 20.9), (3.1, -3.1)]),
        opening(box(17, 13, 24, 17.4, 0)),      # the right side would end in a claw
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
