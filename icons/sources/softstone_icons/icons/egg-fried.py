"""An uneven white with its yolk."""
from softstone_icons.parts import *

LUCIDE = 'egg-fried'
CATEGORY = 'life'
TAGS = 'food, breakfast, pan, yolk'
STATUS = 'approved'


def draw():
    white = [(1.4, 1.2, (6, 6)), (13.6, 1.2, (5, 4)), (16, 6.4, 2.4), (22.9, 7.4, (4, 5)), (22.6, 20.6, (6.2, 5)),
             (15, 20, 1.6), (13, 22.9, (1.8, 3.4)), (1, 22.6, (6, 5)), (3, 12.6, 3)]
    return Icon(body(white), line(*round_form(11.1, 12.8, 3.4), closed=True))
