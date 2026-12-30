"""A letter with its flap up. The pocket holds with both lower bends."""
from softstone_icons.parts import *

LUCIDE = 'mail-open'
CATEGORY = 'people'
TAGS = 'read, opened email, letter'
STATUS = 'approved'


def draw():
    return Icon(
        body([(1.5, 8.4, 2.8), (12, 1.1, 3.4), (22.5, 8.4, 2.8), (22.5, 22.5, 6.2), (1.5, 22.5, 6.2)]),
        line((1.5, 11), (12, 17.2, 3.2), (22.5, 11)),
    )
