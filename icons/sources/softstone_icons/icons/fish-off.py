"""Off: `fish` under the slash. The upper tip of the tail goes, it would be a crumb. The eye
stays."""
from softstone_icons.parts import *

LUCIDE = 'fish-off'
CATEGORY = 'life'
TAGS = 'no fish, allergy, vegan, sea, food'
STATUS = 'approved'


def draw():
    upper = [(.8, 3.8, 2.4), (7.2, 8.2, 1.8), (11.4, 3.6, (3.4, 3.4)), (21.6, 3.4, (6.6, 6.4)), (23.2, 12, 2.2)]
    points = [(3.1, 12, 1.4), *upper, *[(x, 24 - y, b[::-1] if isinstance(b, tuple) else b)
                                        for x, y, b in reversed(upper[:-1])]]
    return Icon(
        body(blunt(blunt(points, 9, 1.3, 1), 1, 1.3, 1), white=grow(points, -LINE)),
        dot(17.4, 9.3),
        clear([(0, 0), (24, 24), (25.8, 22.2), (1.8, -1.8)]), clear([(0, 0), (7.4, 7.4), (6, 9.4), (3.2, 12),
               (-3, 12)]),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
