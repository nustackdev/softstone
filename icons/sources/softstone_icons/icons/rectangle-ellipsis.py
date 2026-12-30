"""The three dots of `circle-ellipsis` in a flat board."""
from softstone_icons.parts import *

LUCIDE = 'rectangle-ellipsis'
CATEGORY = 'status'
TAGS = 'password, pin, code, more, input, field'
STATUS = 'approved'


def draw():
    return Icon(body(box(1.5, 4.5, 22.5, 19.5, FIRM, FIRM, 5, FIRM)), [dot(x, 12, 1.4) for x in (7, 12, 17)])
