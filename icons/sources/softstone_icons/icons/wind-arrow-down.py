"""Two gusts of wind and an arrow that points down above them."""
from softstone_icons.parts import *

LUCIDE = 'wind-arrow-down'
CATEGORY = 'things'
TAGS = 'downdraft, weather, air pressure, breeze'
STATUS = 'approved'


def draw():
    return Icon(
        line((1.6, 13.6), (21.7, 13.6, 3.4), (21.7, 6.6, 3.4), (16.8, 6.6, 2.4), (16.8, 9.6), heavy=2.4),
        line((1.6, 17.8), (16.6, 17.8, 2.2), (16.6, 21.7, 2), (10.8, 21.7), heavy=2.4),
        [line(*p.points, heavy=2.4) for p in arrow(90, 8, 5.6, 8.8, 4.4, 2.6)], sign=True,
    )
