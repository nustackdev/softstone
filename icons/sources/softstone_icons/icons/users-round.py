"""A round person, and behind it the head and the shoulder of another, both cut straight."""
from softstone_icons.parts import *

LUCIDE = 'users-round'
CATEGORY = 'people'
TAGS = 'people, team, group, members'
STATUS = 'approved'


def draw():
    return Icon(
        head(16.6, 7.2, 4.7, 4.7), clear(box(0, 0, 15.8, 14, 0)),
        body(mirror([(9, 21.8, 1.5), (10.4, 13.9, (5.6, 5.5))], 16)), clear(box(0, 13, 17.4, 24, 0)),
        opening([(14, 19.2), (20.5, 19.2), (21.52, 25), (14, 25)]),
        over(body(mirror([(1, 22.8, 1.5), (2.5, 13.2, (7.4, 6.4))], 8.9)), gap=1.8),
        opening([(3.5, 19.8), (14.3, 19.8), (15.1, 25), (2.7, 25)]),
        head(8.9, 6.5, 5, 5),
    )
