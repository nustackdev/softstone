"""The closing quotes of softstone display: a block that runs on into a short tail."""
from softstone_icons.parts import *

LUCIDE = 'quote'
CATEGORY = 'writing'
TAGS = 'citation, blockquote, testimonial, speech'
STATUS = 'approved'


def draw():
    mark = [(1.2, 3, 3), (10.9, 3, 3), (10.9, 21, (8.6, 6)), (3, 21, 1.6), (3, 15.3, 1.6), (5.2, 15.3, .6),
            (5.2, 11.7, .6), (1.2, 11.7, 3)]
    return Icon(body(mark), body(move(mark, 11.9, 0)))
