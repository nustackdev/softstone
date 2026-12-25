"""A ring and an arrow to the upper right."""
from nuglyph.parts import *

LUCIDE = 'mars'
CATEGORY = 'people'
TAGS = 'male, man, gender, sex'
STATUS = 'draft'
ALLOWED = {'thick': 'the shaft and both lines of the head meet in one corner'}


def draw():
    return Icon(
        line(*round_form(9.3, 14.7, 7), closed=True),
        line((14.9, 9.1), (20.6, 3.4)),
        line((14, 2.4), (21.6, 2.4, 2.2), (21.6, 10)),
        sign=True)
