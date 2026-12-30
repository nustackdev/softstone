"""The person of `user-plus` with an x in the same place."""
from softstone_icons.parts import *

LUCIDE = 'user-x'
CATEGORY = 'people'
TAGS = 'block person, reject, delete member'
STATUS = 'approved'


def draw():
    return Icon(head(8.1, 6.4, 4.6, 5.1), shoulders(1, 15.2, 13.4, 22.8), feet(1, 15.2, 22.8),
                x_mark(19.85, 17.4, 2.45))
