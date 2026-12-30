"""A page with two braces."""
from softstone_icons.parts import *

LUCIDE = 'file-braces'
CATEGORY = 'files'
TAGS = 'json, object, curly brackets, code'
STATUS = 'approved'


def draw():
    half = [[(10.6, y), (9.1, y, 1.3), (9.1, 15.6, 1.3), (7, 15.6)] for y in (13.1, 18.1)]
    other = [[(24 - p[0], *p[1:]) for p in points] for points in half]
    return Icon(page(), [line(*points) for points in half + other])
