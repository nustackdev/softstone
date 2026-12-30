"""A slant between two dots in a plain sheet: the rings of `percent` have no room here."""
from softstone_icons.parts import *

LUCIDE = 'square-percent'
CATEGORY = 'status'
TAGS = 'rate, discount, sale, share'
STATUS = 'approved'


def draw():
    return Icon(square(), line((8.2, 15.8), (15.8, 8.2)), dot(8.5, 8.5, 1.5), dot(15.5, 15.5, 1.5))
