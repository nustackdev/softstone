"""A true round record with light on two sides."""
from softstone_icons.parts import *

LUCIDE = 'disc-3'
CATEGORY = 'media'
TAGS = 'music, vinyl, album, record, dj'
STATUS = 'approved'
CURVE = 'a record turns, with our curve it is a button or a camera'


def draw():
    return Icon(
        body(wheel(12, 12, 10.5)), line(arc(12, 12, 6, 190, 260)), line(arc(12, 12, 6, 10, 80)), dot(12, 12, 2.2))
