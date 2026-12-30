"""A sheet hung by its corner, with a hole for the string."""
from softstone_icons.parts import *

LUCIDE = 'tag'
CATEGORY = 'things'
TAGS = 'label, price, category, version'
STATUS = 'approved'


def draw():
    return Icon(
        body([(1.5, 1.5, FIRM), (12.2, 1.5, 2), (23.9, 13.2, 4), (13.2, 23.9, 4), (1.5, 12.2, 2)]),
        dot(7.4, 7.4, 1.7),
    )
