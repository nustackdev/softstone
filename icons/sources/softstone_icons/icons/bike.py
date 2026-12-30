from softstone_icons.parts import *

LUCIDE = 'bike'
CATEGORY = 'things'
TAGS = 'bicycle, cycling, ride, sport'
STATUS = 'approved'
CURVE = 'a wheel is most of this icon and has to roll, with our curve it is a tile'


def draw():
    head = dot(16.6, 4.1)
    head.points = wheel(16.6, 4.1, 1.8)
    return Icon(
        [line(*wheel(x, 18.6, 3.2), closed=True, heavy=2.3) for x in (5.2, 18.8)],
        line((12, 18), (12, 13.4, 1.4), (8.6, 10.6, 1.6), (13, 7.2, 1.6), (15, 10.6, 1.2), (18.2, 10.6), heavy=2.6),
        head,
        sign=True,
    )
