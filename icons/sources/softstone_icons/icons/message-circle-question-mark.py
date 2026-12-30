"""The bubble of `message-circle` with the question mark of `circle-question-mark`, a little lower."""
from softstone_icons.parts import *

LUCIDE = 'message-circle-question-mark'
CATEGORY = 'people'
TAGS = 'help, ask, support, faq'
STATUS = 'approved'


def draw():
    return Icon(
        body([(1.2, 2, 9), (22.8, 2, (9, 8)), (22.8, 18.8, (8, 9)), (9, 18.8, 2), (1.2, 23.4, (1.4, 1.6))]),
        line((8.6, 6.5), (15.1, 6.5, 2.7), (15.1, 9.7, 1.9), (12, 10.5, 1.1), (12, 11.3)),
        dot(12, 14.1, 1.35, 1.15),
    )
