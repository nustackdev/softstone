"""A capital M in a plain sheet."""
from softstone_icons.parts import *

LUCIDE = 'square-m'
CATEGORY = 'status'
TAGS = 'letter, metro, medium, initial'
STATUS = 'approved'


def draw():
    return Icon(square(), line((7, 17), (7, 7, .5), (12, 11.2, 1), (17, 7, .5), (17, 17)))
