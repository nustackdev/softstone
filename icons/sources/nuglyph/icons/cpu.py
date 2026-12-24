"""A chip on its pins, with the die in the middle. Four equal corners, pins on all sides."""
from nuglyph.parts import *

LUCIDE = 'cpu'
CATEGORY = 'code'
TAGS = 'processor, chip, hardware, compute'
STATUS = 'approved'


def draw():
    pins = [line(*turn([(x, 1.2), (x, 5.5)], 90 * k), ink=True) for k in range(4) for x in (9, 15)]
    return Icon(pins, body(box(4, 4, 20, 20, FIRM)), line(*box(9, 9, 15, 15, 1), closed=True))
