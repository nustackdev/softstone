"""A dot and two waves on each side, each wave one bend."""
from softstone_icons.parts import *

LUCIDE = 'radio'
CATEGORY = 'code'
TAGS = 'live, broadcast, signal, stream, on air'
STATUS = 'approved'


def draw():
    waves = [(15.9, 7), (18.8, 12, 5.6), (15.9, 17)], [(18.7, 3.6), (23.6, 12, 9), (18.7, 20.4)]
    return Icon(
        dot(12, 12, 2.1),
        [[line(*w, heavy=2.4), line(*turn(w, 180), heavy=2.4)] for w in waves], sign=True,
    )
