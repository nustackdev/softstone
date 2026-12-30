"""The round person, narrower and to the left, so the plus has its place and no shoulder is cut."""
from softstone_icons.parts import *

LUCIDE = 'user-round-plus'
CATEGORY = 'people'
TAGS = 'invite, add person, new member'
STATUS = 'approved'


def draw():
    return Icon(
        head(8.3, 6.5, 4.9, 4.9), body(mirror([(1, 22.8, 1.5), (2.3, 13.2, (7.2, 6))], 8.3)),
        opening([(3.4, 19.8), (13.2, 19.8), (13.9, 25), (2.7, 25)]),
        plus_mark(19.8, 17.4, 3),
    )
