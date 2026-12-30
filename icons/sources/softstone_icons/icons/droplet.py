"""One full belly under a soft point: two wide bends on each side and hardly a foot."""
from softstone_icons.parts import *

LUCIDE = 'droplet'
CATEGORY = 'things'
TAGS = 'water, liquid, drop, ink'
STATUS = 'approved'


def draw():
    return Icon(body(mirror([(6.7, 23, (5.3, 5.1)), (2.1, 14, (4.9, 8.2)), (12, -.1, 3.4)])))
