"""One row, and two that hang from it on a trunk."""
from softstone_icons.parts import *

LUCIDE = 'list-tree'
CATEGORY = 'signs'
TAGS = 'outline, hierarchy, nested, structure'
STATUS = 'approved'


def draw():
    return Icon(
        line((8, 5), (21.5, 5)), line((13, 12), (21.5, 12)), line((13, 19), (21.5, 19)),
        line((3.5, 4), (3.5, 19, 4.4), (9.5, 19)), line((3.5, 12), (9.5, 12)),
        sign=True,
    )
