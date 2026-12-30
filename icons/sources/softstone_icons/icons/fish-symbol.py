"""Two bends that meet in the nose and cross before the tail."""
from softstone_icons.parts import *

LUCIDE = 'fish-symbol'
CATEGORY = 'life'
TAGS = 'ichthys, christian, food, sea, allergy'
STATUS = 'approved'


def draw():
    return Icon(line((1.9, 16.8), (12.2, 3.6, (9, 9.6)), (21.7, 12, .8), (12.2, 20.4, (9.6, 9)), (1.9, 7.2)),
    sign=True)
