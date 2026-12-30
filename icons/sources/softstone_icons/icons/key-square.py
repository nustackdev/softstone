"""The key of key-round with a square bow that stands on its corner, as in lucide, and a slot for the hole."""
from softstone_icons.parts import *

LUCIDE = 'key-square'
CATEGORY = 'code'
TAGS = 'password, access, secret, login'
STATUS = 'approved'


def draw():
    return Icon(
        body([
            (15.2, 0, 3.8), (24, 8.8, 3.8), (15.2, 17.6, (3.8, 2.6)), (12.6, 15, .8), (11.6, 16, .7), (11.6, 19, 1.2),
            (8, 19, 1.2), (8, 22.6, 1.6), (1.4, 22.6, 2), (1.4, 17.8, 1.6), (8.4, 10.8, .8), (6.4, 8.8, (2.2, 3.8)),
        ]),
        line((14.6, 6), (18, 9.4)),
    )
