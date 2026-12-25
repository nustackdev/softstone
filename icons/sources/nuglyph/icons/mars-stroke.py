"""The sign of mars with a stroke across its arrow."""
from nuglyph.parts import *

LUCIDE = 'mars-stroke'
CATEGORY = 'people'
TAGS = 'transgender, gender, male, sex'
STATUS = 'draft'
ALLOWED = {'thick': 'the shaft and both lines of the head meet in one corner'}


def draw():
    return Icon(
        line(*round_form(8.3, 15.7, 6), closed=True),
        line((13.4, 10.6), (20.6, 3.4)),
        line((15.2, 2.4), (21.6, 2.4, 2.2), (21.6, 8.8)),
        line((13.1, 5.5), (18.5, 10.9)),
        sign=True)
