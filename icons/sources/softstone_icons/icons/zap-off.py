"""Off: the bolt of zap, struck through. The lower half leans on the slash, the white runs along its upper side only."""
from softstone_icons.parts import *

LUCIDE = 'zap-off'
CATEGORY = 'things'
TAGS = 'no flash, power off, lightning off, no energy'
STATUS = 'approved'


def draw():
    half = [(14.9, -1, 1), (15, 8.4, 1), (23.6, 8.4, 3)]       # its inner corners stand off the slash
    shape = half + turn(half, 180)
    white = grow(shape, -LINE)
    for k in (5, 3, 2, 0):
        shape = blunt(shape, k, 2.5, 2.2)
    return Icon(
        body(shape, white=white),
        clear([(0, 0), (24, 24), (25.9, 22.1), (1.9, -1.9)]),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
