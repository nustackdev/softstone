"""An arrow from an empty frame down to a solid one."""
from softstone_icons.parts import *

LUCIDE = 'replace'
CATEGORY = 'writing'
TAGS = 'swap, exchange, search, change'
STATUS = 'approved'


def draw():
    frame = [line(*turn([(15.5, 4.4), (15.5, 2.5, 1.4), (17.4, 2.5)], 90 * k, 18.5, 5.5)) for k in range(4)]
    return Icon(
        body(box(1.5, 14.3, 9.7, 22.5, 2, 2, 3.4, 2)),
        frame,
        line((11.6, 2.5), (6, 2.5, 4), (6, 10.9), filled=((11.6, 2.7), (6, 2.7, 4), (6, 10.9)), heavy=2.4),
        line((1.7, 6.9), (6, 11.2, 2.5), (10.3, 6.9), heavy=2.4),
    )
