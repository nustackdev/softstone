"""The person of `user-plus` with a check in the same place."""
from softstone_icons.parts import *

LUCIDE = 'user-check'
CATEGORY = 'people'
TAGS = 'verified person, accept, approved member'
STATUS = 'approved'


def draw():
    return Icon(head(8.1, 6.4, 4.6, 5.1), shoulders(1, 15.2, 13.4, 22.8), feet(1, 15.2, 22.8),
                line((17.3, 17.4), (19.2, 19.5, 1.1), (22.4, 14.7)))
