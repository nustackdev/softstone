"""The person of `user-plus` with a minus in the same place."""
from softstone_icons.parts import *

LUCIDE = 'user-minus'
CATEGORY = 'people'
TAGS = 'remove person, remove member, kick'
STATUS = 'approved'


def draw():
    return Icon(head(8.1, 6.4, 4.6, 5.1), shoulders(1, 15.2, 13.4, 22.8), feet(1, 15.2, 22.8),
                minus_mark(19.8, 17.4, 3))
