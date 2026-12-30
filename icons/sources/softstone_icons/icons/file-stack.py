"""A page in front, and the edges of two behind it. The page is small: its slanted corner is enough,
a fold would clot."""
from softstone_icons.parts import *

LUCIDE = 'file-stack'
CATEGORY = 'files'
TAGS = 'documents, pages, pile, versions'
STATUS = 'approved'


def draw():
    return Icon(
        body([(9.5, 1.3, 3.4), (17.1, 1.3, 1.4), (22.5, 6.7, 1.4), (22.5, 14.7, 4.6), (9.5, 14.7, 3.4)]),
        line((6.5, 5.5), (6.5, 17.7, 4.8), (18, 17.7)), line((2.5, 9.5), (2.5, 21.7, 4.8), (14, 21.7)),
    )
