"""A body on four arms, a rotor at the end of each."""
from softstone_icons.parts import *

LUCIDE = 'drone'
CATEGORY = 'things'
TAGS = 'quadcopter, camera, aerial, flight, robot'
STATUS = 'approved'


def draw():
    return Icon(
        [line(*turn([(9, 9), (5.2, 5.2)], 90 * k), ink=True, heavy=2.4) for k in range(4)],
        [[clear(round_form(x, y, 4.2)), line(*round_form(x, y, 3.2), closed=True, ink=True, heavy=2.4)]
         for x in (5.3, 18.7) for y in (5.3, 18.7)],
        body(box(8, 7.6, 16, 16.4, 2)),
    )
