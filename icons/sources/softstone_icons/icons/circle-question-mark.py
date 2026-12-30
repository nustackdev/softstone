"""The question mark of softstone display in a round body: a flat flag, one full bend, a short stem and a dot."""
from softstone_icons.parts import *

LUCIDE = 'circle-question-mark'
CATEGORY = 'status'
TAGS = 'help, support, unknown, faq'
STATUS = 'approved'


def draw():
    return Icon(
        circle(),
        line((8.4, 7.1), (14.9, 7.1, 2.7), (14.9, 10.3, 1.9), (11.8, 11.2, 1.2), (11.8, 13.4)),
        dot(11.8, 16.4),
    )
