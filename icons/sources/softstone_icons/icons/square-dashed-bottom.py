"""A sheet with a dashed lower edge, the dashes of `square-dashed`. When filled they are the teeth of a torn edge.
Its corners are smaller than FIRM: every piece ends straight."""
from softstone_icons.parts import *

LUCIDE = 'square-dashed-bottom'
CATEGORY = 'status'
TAGS = 'cut line, tear off, border, coupon'
STATUS = 'approved'


def draw():
    return Icon(body(box(1.5, 1.5, 22.5, 22.5, 3.2)), [clear(box(x, 19.5, x + 3, 24, 0)) for x in (6, 15)])
