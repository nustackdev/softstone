"""Scissors in a plain sheet. The finger rings are small, but without their holes nobody sees scissors."""
from softstone_icons.parts import *

LUCIDE = 'square-scissors'
CATEGORY = 'status'
TAGS = 'cut, trim, clip, snip'
STATUS = 'approved'


def draw():
    return Icon(
        square(), [line(*round_form(8.1, y, 2.1), closed=True) for y in (8.1, 15.9)],
        line((9.6, 9.6), (17, 17)), line((9.6, 14.4), (17, 7)),
    )
