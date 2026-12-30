"""Two halves, seen from above, with four lobes each. The folds are steps in the outer edge, so the solid has them too,
and one runs in as a groove. The line between the halves is 3 wide when filled, two whole pixels at 16."""
from softstone_icons.parts import *

LUCIDE = 'brain'
CATEGORY = 'code'
TAGS = 'mind, think, intelligence, ai, memory'
STATUS = 'approved'


def draw():
    half = [
        (12, 21, .8), (9.8, 23.1, 2.1), (4.7, 22, 2.5), (4.3, 18.7, .8), (1.3, 17.2, 2.4), (1, 12.9, 1.8),
        (3.3, 11.6, .8), (1.4, 9.9, 1.7), (2.1, 5.9, 2), (5.1, 4.9, .8), (6, 1.7, 2), (9.9, .9, 2), (12, 3, .8),
    ]
    white = [
        (6.6, 20.7, 1.7), (6.2, 17.4, 1.6), (3.4, 15.9, .95), (3.1, 14, .9), (6.6, 12, 2.4), (3.6, 9.2, .9),
        (3.9, 7.3, .9), (6.9, 6.4, 1.6), (7.6, 3.3, 1.5),
    ]
    groove = [(3, 11.7), (7.4, 12.6)]
    return Icon(
        body(mirror(half), white=mirror(white)), line((12, 2.4), (12, 21.6), heavy=3),
        line(*groove, heavy=2.4), line(*[(24 - x, y) for x, y in groove], heavy=2.4),
    )
