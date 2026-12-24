"""A triangle, a square and a true circle: like `circle`, it shows the shapes themselves."""
from nuglyph.icon import disc
from nuglyph.parts import *

LUCIDE = 'shapes'
CATEGORY = 'code'
TAGS = 'forms, triangle, square, circle, objects'
STATUS = 'approved'
CURVE = 'it shows the shapes themselves, and one is a circle'


def draw():
    return Icon(
        body(mirror([(5.8, 11, 2), (12, .2, 2.6)])),
        body(box(1.5, 13, 11, 22.5, 1.8)),
        disc(17.6, 17.7, 4.9),
    )
