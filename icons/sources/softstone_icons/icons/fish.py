"""A full round body that narrows to a wide tail with blunt tips, and an eye."""
from softstone_icons.parts import *

LUCIDE = 'fish'
CATEGORY = 'life'
TAGS = 'animal, sea, food, water'
STATUS = 'approved'


def draw():
    upper = [(.8, 3.8, 2.4), (7.2, 8.2, 1.8), (11.4, 3.6, (3.4, 3.4)), (21.6, 3.4, (6.6, 6.4)), (23.2, 12, 2.2)]
    points = [(3.1, 12, 1.4), *upper, *[(x, 24 - y, b[::-1] if isinstance(b, tuple) else b)
                                        for x, y, b in reversed(upper[:-1])]]
    return Icon(
        body(blunt(blunt(points, 9, 1.3, 1), 1, 1.3, 1), white=grow(points, -LINE)),
        dot(17, 10),
    )
