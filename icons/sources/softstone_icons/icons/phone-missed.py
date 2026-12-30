"""The handset of `phone`, and an x where the call would be."""
from softstone_icons.parts import *

LUCIDE = 'phone-missed'
CATEGORY = 'people'
TAGS = 'missed call, declined, not answered'
STATUS = 'approved'


def draw():
    return Icon(
        body([
            (1.3, 1.3, 2.8), (8.2, 1.3, 2.4), (9.6, 8.2, 1.7), (6.9, 10.6, 1.3), (8.6, 15.4, 2.8), (13.4, 17.1, 1.3),
            (15.8, 14.4, 1.7), (22.7, 15.8, 2.4), (22.7, 22.7, 2.8), (1.3, 22.7, 16)]),
        line((13.6, 2.6), (21.4, 10.4), heavy=2.4), line((21.4, 2.6), (13.6, 10.4), heavy=2.4),
    )
