"""The left half of brain, and three wires that leave it, each to a dot."""
from softstone_icons.parts import *

LUCIDE = 'brain-circuit'
CATEGORY = 'code'
TAGS = 'ai, machine learning, neural, artificial intelligence'
STATUS = 'approved'


def draw():
    half = [
        (12.4, 23.1, 2.4), (4.7, 22, 2.5), (4.3, 18.7, .8), (1.3, 17.2, 2.4), (1, 12.9, 1.8),
        (3.3, 11.6, .8), (1.4, 9.9, 1.7), (2.1, 5.9, 2), (5.1, 4.9, .8), (6, 1.7, 2), (12.4, .9, 2.4),
    ]
    white = [
        (10.4, 20.9, 1), (6.6, 20.7, 1.7), (6.2, 17.4, 1.6), (3.4, 15.9, .95), (3.1, 14, .9), (6.6, 12, 2.4),
        (3.6, 9.2, .9), (3.9, 7.3, .9), (6.9, 6.4, 1.6), (7.6, 3.3, 1.5), (10.4, 3.1, 1),
    ]
    wires = [(11.4, 7.4), (18.6, 7.4, 3), (18.6, 3)], [(11.4, 12), (20.6, 12)], \
        [(11.4, 16.6), (18.6, 16.6, 3), (18.6, 21)]
    return Icon(
        body(half, white=white), line((3, 11.7), (7.4, 12.6), heavy=2.4), [line(*w, ink=True) for w in wires],
        [dot(x, y, 1.8, ink=True) for x, y in ((18.6, 3.2), (20.8, 12), (18.6, 20.8))],
    )
