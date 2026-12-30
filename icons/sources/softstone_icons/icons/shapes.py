"""A triangle, a square and a true circle: like `circle`, it shows the shapes themselves."""
from softstone_icons.icon import disc
from softstone_icons.parts import *

LUCIDE = 'shapes'
CATEGORY = 'code'
TAGS = 'forms, triangle, square, circle, objects'
STATUS = 'approved'
CURVE = 'it shows the shapes themselves, and one is a circle'


def draw():
    return Icon(body(triangle(12, 7.13, 13.4), white=grow(triangle(12, 7.13, 9.94), -1)),
                body(box(1.5, 13, 11, 22.5, 2.6)), disc(17.6, 17.7, 4.9))
