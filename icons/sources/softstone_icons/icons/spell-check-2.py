"""The A of softstone display, and below it the wave that marks a wrong word."""
from softstone_icons.parts import *

LUCIDE = 'spell-check-2'
CATEGORY = 'writing'
TAGS = 'spelling, typo, proofread, wavy line'
STATUS = 'approved'
ALLOWED = {'thick': 'the narrow flat crown of the A, as in softstone display'}


def draw():
    wave = [(2.4 + 3.2 * k, 22.4 if k % 2 else 18.4, *((2.1,) if 0 < k < 6 else ())) for k in range(7)]
    wave[0], wave[-1] = (3.2, 19.4), (20.8, 19.4)
    return Icon(
        line((5.8, 19.2), (12, .4), (18.2, 19.2), heavy=2.6), line((12, 1.4), (12, 5.8), heavy=2.6),
        line((8.1, 11.6), (15.9, 11.6), heavy=2.6),
        clear(box(3, -3, 21, 1.4, 0)), clear(box(3, 15.6, 21, 27, 0)),
        line(*wave, heavy=2.4),
        sign=True,
    )
