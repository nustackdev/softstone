"""The T of `type` as a hollow form. Filled it is a very bold T."""
from softstone_icons.parts import *

LUCIDE = 'type-outline'
CATEGORY = 'writing'
TAGS = 'outlined text, font, letter, stroke'
STATUS = 'approved'


def draw():
    return Icon(body([
        (1.5, 2, 2.2), (22.5, 2, 2.2), (22.5, 9.2, 2.2), (15.6, 9.2, .8), (15.6, 22, 2.2), (8.4, 22, 2.2),
        (8.4, 9.2, .8), (1.5, 9.2, 2.2),
    ]))
