"""One round form, full below and narrower above."""
from nuglyph.parts import *

LUCIDE = 'egg'
CATEGORY = 'life'
TAGS = 'food, breakfast, easter, protein, chicken'
STATUS = 'draft'


def draw():
    return Icon(body(mirror([(5.2, 22.9, (6.8, 4.4)), (3, 13.6, (4.9, 7)), (7.2, 1.1, (5.9, 4.8))])))
