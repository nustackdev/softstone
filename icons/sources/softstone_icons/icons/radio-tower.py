"""A mast with a round head on a foot, and two waves on each side of the head."""
from softstone_icons.parts import *

LUCIDE = 'radio-tower'
CATEGORY = 'code'
TAGS = 'antenna, broadcast, signal, mast, station'
STATUS = 'approved'
ALLOWED = {'white': 'two legs that meet at the head end in a wedge'}


def draw():
    waves = [(16.8, 4.2), (18.9, 7.8, 4), (16.8, 11.4)], [(19.3, 1.7), (23.1, 7.8, 7), (19.3, 13.9)]
    return Icon(
        dot(12, 7.8, 2.7),
        line((12, 8), (7.8, 21.6), heavy=2.4), line((12, 8), (16.2, 21.6), heavy=2.4),
        line((5.4, 21.6), (18.6, 21.6), heavy=2.4),
        [[line(*w, heavy=2.4), line(*[(24 - p[0], *p[1:]) for p in w], heavy=2.4)] for w in waves], sign=True,
    )
