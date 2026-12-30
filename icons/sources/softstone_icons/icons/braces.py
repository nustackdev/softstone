"""Two bends meet in the point of each brace."""
from softstone_icons.parts import *

LUCIDE = 'braces'
CATEGORY = 'code'
TAGS = 'json, object, curly brackets, code'
STATUS = 'approved'


def draw():
    half = [
        line((9, 2.6), (5.8, 2.6, 3), (5.8, 12, 3), (2.4, 12)),
        line((9, 21.4), (5.8, 21.4, 3), (5.8, 12, 3), (2.4, 12)),
    ]
    return Icon(half, [line(*mirror_line(p.points)) for p in half], sign=True)


def mirror_line(points):
    """the other side of the pair"""
    return [(24 - p[0], *p[1:]) for p in points]
