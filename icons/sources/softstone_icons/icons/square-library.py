"""Two books and one that leans on them, as lines in a plain sheet."""
from softstone_icons.parts import *

LUCIDE = 'square-library'
CATEGORY = 'status'
TAGS = 'books, shelf, collection, reading'
STATUS = 'approved'


def draw():
    return Icon(square(), line((7.2, 7), (7.2, 17)), line((11.2, 7), (11.2, 17)), line((15, 7), (17, 17)))
