"""A ring on a cross."""
from nuglyph.parts import *

LUCIDE = 'venus'
CATEGORY = 'people'
TAGS = 'female, woman, gender, sex'
STATUS = 'draft'


def draw():
    return Icon(
        line(*round_form(12, 8.4, 6.4), closed=True),
        line((12, 14.8), (12, 23)),
        line((7.4, 19.2), (16.6, 19.2)),
        sign=True)
