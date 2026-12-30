"""Two lenses with a bridge and two temples that lean back."""
from softstone_icons.parts import *

LUCIDE = 'glasses'
CATEGORY = 'life'
TAGS = 'read, view, eyewear, sight, reader'
STATUS = 'approved'


def draw():
    side = [(2.2, 14.4), (4.6, 5, 2.6), (8, 5)]
    return Icon(
        line(*round_form(6, 15.4, 3.9), closed=True, heavy=2.4),
        line(*round_form(18, 15.4, 3.9), closed=True, heavy=2.4),
        line((9.6, 13.8), (14.4, 13.8), heavy=2.4),
        line(*side, heavy=2.4), line(*[(24 - p[0], *p[1:]) for p in side], heavy=2.4),
        sign=True,
    )
