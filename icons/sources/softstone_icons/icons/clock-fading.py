"""The ring of a clock that breaks up on its left side, and its hands."""
from softstone_icons.parts import *

LUCIDE = 'clock-fading'
CATEGORY = 'people'
TAGS = 'time running out, expiring, temporary, disappearing'
STATUS = 'approved'


def draw():
    gaps = [turn([(26, 10.4), (26, 13.6), (17, 12.8), (17, 11.2)], at) for at in (50, 108, 156, 198, 240)]
    return Icon(line(*round_form(12, 12, 9.5), closed=True), [clear(gap) for gap in gaps],
                line((12, 6.4), (12, 12.8, 1.4), (16, 14.9)), sign=True)
