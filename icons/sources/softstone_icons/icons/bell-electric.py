"""A true round gong on its box, the clapper on a bent arm, and a line that rings."""
from softstone_icons.parts import *

LUCIDE = 'bell-electric'
CATEGORY = 'things'
TAGS = 'school bell, doorbell, alarm, ring, fire alarm'
STATUS = 'approved'
CURVE = 'a gong of ours is a tile with a hole, the bell became a camera'


def draw():
    return Icon(
        body(box(3.9, 13, 13.9, 22.8, 1, 1, 3, 3)),
        over(body(wheel(8.9, 8.9, 7.9))), dot(8.9, 8.9, 1.7),
        line((12.9, 20.2), (20, 20.2, 3.4), (20, 14.2)), dot(20, 14.2, 2.3),
        line((18, 1.8), (21, 4.6, 2.4), (21, 8.4), heavy=2.4),
    )
