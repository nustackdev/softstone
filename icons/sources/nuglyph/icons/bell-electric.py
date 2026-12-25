"""A round gong on its box, the clapper on a bent arm, and a line that rings."""
from nuglyph.parts import *

LUCIDE = 'bell-electric'
CATEGORY = 'things'
TAGS = 'school bell, doorbell, alarm, ring, fire alarm'
STATUS = 'draft'


def draw():
    return Icon(
        body(box(3.6, 13, 13.6, 22.8, 1, 1, 3, 3)),
        over(body(round_form(8.7, 8.7, 7.5))), dot(8.7, 8.7, 1.7),
        line((12.6, 20.2), (20, 20.2, 3.4), (20, 14.2)),
        dot(20, 14.2, 2.3),
        line((17.6, 1.8), (20.8, 4.6, 2.4), (20.8, 8.4), heavy=2.4),
    )
