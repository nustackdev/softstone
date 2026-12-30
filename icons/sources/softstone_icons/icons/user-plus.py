"""The person stands to the left, so the plus has its place and no shoulder is cut."""
from softstone_icons.parts import *

LUCIDE = 'user-plus'
CATEGORY = 'people'
TAGS = 'invite, add person, new member'
STATUS = 'approved'


def draw():
    return Icon(head(8.1, 6.4, 4.6, 5.1), shoulders(1, 15.2, 13.4, 22.8), feet(1, 15.2, 22.8), plus_mark(19.8, 17.4, 3))
