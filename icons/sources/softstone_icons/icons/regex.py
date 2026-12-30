"""A dot and a star, the two signs everyone knows from a pattern."""
from softstone_icons.parts import *

LUCIDE = 'regex'
CATEGORY = 'writing'
TAGS = 'pattern, search, match, expression'
STATUS = 'approved'
ALLOWED = {'thick': 'three lines cross in one point'}


def draw():
    star = [line(*turn([(15.9, 1.4), (15.9, 14.8)], 60 * k, 15.9, 8.1), heavy=2.8) for k in range(3)]
    return Icon(body(box(1.5, 15, 9, 22.5, 2, 2, 2, 2)), star)
