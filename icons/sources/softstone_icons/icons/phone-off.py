"""The handset lies along the usual slash, so this one runs the other way, as in lucide."""
from softstone_icons.parts import *

LUCIDE = 'phone-off'
CATEGORY = 'people'
TAGS = 'no call, hang up, muted, disconnect'
STATUS = 'approved'


def draw():
    return Icon(
        body([
            (1.3, 1.3, 2.8), (8.2, 1.3, 2.4), (9.6, 8.2, 1.7), (6.9, 10.6, 1.3), (8.6, 15.4, 2.8), (13.4, 17.1, 1.3),
            (15.8, 14.4, 1.7), (22.7, 15.8, 2.4), (22.7, 22.7, 2.8), (1.3, 22.7, 16)]),
        clear([(25, -1), (-1, 25), (-4.7, 25), (21.3, -1)]),
        opening([(2, 22), (7, 17), (8.8, 18.8), (3.8, 23.8)]),      # three lines would meet in one place
        line((21.4, 2.6), (2.6, 21.4), ink=True),
    )
