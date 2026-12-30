"""The ring of `clock-fading`, which breaks up on its left side, and a plus."""
from softstone_icons.parts import *

LUCIDE = 'circle-fading-plus'
CATEGORY = 'status'
TAGS = 'story, add, new status, temporary'
STATUS = 'approved'


def draw():
    gaps = [turn([(26, 10.4), (26, 13.6), (17, 12.8), (17, 11.2)], at) for at in (50, 108, 156, 198, 240)]
    return Icon(line(*round_form(12, 12, 9.5), closed=True), [clear(gap) for gap in gaps], plus_mark(r=4.6), sign=True)
