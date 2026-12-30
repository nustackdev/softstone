"""A chip on its pins, with the die in the middle. Four equal corners, pins on all sides.
Its corners are smaller than FIRM: the pins need a straight side."""
from softstone_icons.parts import *

LUCIDE = 'cpu'
CATEGORY = 'code'
TAGS = 'processor, chip, hardware, compute'
STATUS = 'approved'


def draw():
    pins = [line(*turn([(x, 1.2), (x, 5.5)], 90 * k), ink=True) for k in range(4) for x in (9.5, 14.5)]
    chip = body(box(4, 4, 20, 20, 3), white=box(6, 6, 18, 18, 1.6))
    return Icon(pins, chip, line(*box(9, 9, 15, 15, 1.4), closed=True))
