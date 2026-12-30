"""Off: the star, struck through. As in shield-off the lower part leans on the slash and the white runs along its upper
side only. The leg beside the slash ends early."""
from softstone_icons.parts import *

LUCIDE = 'star-off'
CATEGORY = 'things'
TAGS = 'unfavourite, unpin, rating, remove'
STATUS = 'approved'


def ray(k, far):
    """a point far from the middle; the first one stands upright, ten go around"""
    a = math.radians(36 * k - 90)
    return 12 + far * math.cos(a), 13 + far * math.sin(a)


def draw():
    shape = [(*ray(k, 6.6 if k % 2 else 13.3), 1.5) for k in range(10)]
    white = blunt(grow(shape, -LINE), 4, 2.2, .7)
    for k in range(8, -1, -2):
        shape = blunt(shape, k, 2.1, .9)
    return Icon(
        body(shape, white=white),
        clear([(0, 0), (24, 24), (25.9, 22.1), (1.9, -1.9)]),
        clear([(24, 13.6), (30, 20), (20, 30), (13.6, 24)]),
        # the short side of the top arm would be a hook
        opening([(4, 2.8), (10.3, 2.8), (12.2, 4.7), (12.2, 12.2)]),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
