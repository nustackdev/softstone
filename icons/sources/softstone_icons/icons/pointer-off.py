"""Off: the hand of pointer, struck through. The palm leans on the slash, the white runs along its
upper side only. The folded fingers stand a little higher, or their joint with the long one would be a thread."""
from softstone_icons.parts import *

LUCIDE = 'pointer-off'
CATEGORY = 'layout'
TAGS = 'no click, no touch, disabled, hand'
STATUS = 'approved'


def draw():
    shape = [
        (7, 1.2, 2.4), (12.5, 1.2, 2.4), (12.5, 5.9, .6), (18.3, 5.9, (1.8, .95)), (18.3, 7.3, .4), (22.5, 7.3, 2.4),
        (22.5, 22.8, 7), (7.9, 22.8, 3.6), (1.1, 16, 1.8), (5.06, 12.06, 1.6), (7, 14, .6)]
    white = [
        (9, 3.2, .7), (10.5, 3.2, .7), (10.5, 7.9, .3), (17.3, 7.9, .3), (17.3, 9.3, .3), (20.5, 9.3, .7),
        (20.5, 20.8, 5), (8.7, 20.8, 2.6), (3.9, 16, .7), (5, 14.9, .7), (7.55, 17.4, .7), (9, 16, .7)]
    return Icon(
        body(shape, white=white), clear([(0, 0), (24, 24), (25.9, 22.1), (1.9, -1.9)]),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
