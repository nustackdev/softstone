"""A true round record with a label round its hub."""
from softstone_icons.parts import *

LUCIDE = 'disc-2'
CATEGORY = 'media'
TAGS = 'record, vinyl, cd, dvd, album, music'
STATUS = 'approved'
CURVE = 'a record turns, with our curve it is a button or a camera'


def draw():
    return Icon(body(wheel(12, 12, 10.5)), line(*wheel(12, 12, 5), closed=True), dot(12, 12))
