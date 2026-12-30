"""The rows of table with a narrow column on the right, where the values are."""
from softstone_icons.parts import *

LUCIDE = 'table-properties'
CATEGORY = 'layout'
TAGS = 'fields, key value, attributes, settings'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 1.5, 22.5, 22.5, 3.2, 3.2, (4.1, 4.4), 3.2)),
        line((15.5, 2.5), (15.5, 21.5)),
        line((2.5, 8.83), (21.5, 8.83), filled=((2.5, 8.17), (21.5, 8.17))),
        line((2.5, 15.17), (21.5, 15.17), filled=((2.5, 15.83), (21.5, 15.83))),
    )
