"""One square loses the part under the other one. What is taken away is dashed."""
from softstone_icons.parts import *

LUCIDE = 'squares-subtract'
CATEGORY = 'status'
TAGS = 'minus, boolean, path, shape, cut out'
STATUS = 'approved'


def draw():
    angle = [(1.5, 1.5, 3.4), (16, 1.5, 2.8), (16, 8, 2), (8, 8, .8), (8, 16, 2), (1.5, 16, 2.8)]
    dashes = [((18, 9), (21.5, 9, 3), (21.5, 14)), ((21.5, 16.6), (21.5, 21.5, 3), (16.6, 21.5)),
              ((14, 21.5), (9, 21.5, 3), (9, 18))]
    return Icon(body(angle), [line(*part) for part in dashes])
