"""The part that two squares share is a body, what is left of them is dashed."""
from softstone_icons.parts import *

LUCIDE = 'squares-intersect'
CATEGORY = 'status'
TAGS = 'and, boolean, path, shape, overlap, common'
STATUS = 'approved'


def draw():
    dashes = [line((2.5, 7.4), (2.5, 2.5, 3), (7.4, 2.5)), line((10, 2.5), (15, 2.5, 3), (15, 6)),
              line((6, 15), (2.5, 15, 3), (2.5, 10))]
    return Icon(dashes, [line(*turn(part.points, 180)) for part in dashes], body(box(8, 8, 16, 16, 2)))
