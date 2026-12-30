"""A record with an open hub."""
from softstone_icons.parts import *

LUCIDE = 'disc'
CATEGORY = 'media'
TAGS = 'record, vinyl, cd, dvd, album, music'
STATUS = 'approved'
CURVE = 'a record turns, with our curve it is a button or a camera'


def draw():
    return Icon(body(wheel(12, 12, 10.5)), hole(wheel(12, 12, 3.2)))
