"""The closed book with the A of `arrow-down-a-z` on its cover."""
from softstone_icons.parts import *

LUCIDE = 'book-a'
CATEGORY = 'writing'
TAGS = 'dictionary, language, alphabet, glossary'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(3.5, 1.5, 20.5, 22.5, 6, FIRM, 1.4, 6)),
        line((20.5, 17), (4.5, 17, 3), (4.5, 20), filled=((20.5, 17), (7, 17))),
        opening(box(17.6, 18, 23, 20.5, 0)),
        line((8.5, 14), (10.1, 6, 1.4), (13.9, 6, 1.4), (15.5, 14)), line((9.4, 10.8), (14.6, 10.8)),
    )
