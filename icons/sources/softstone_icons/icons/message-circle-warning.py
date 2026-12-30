"""The bubble of `message-circle` with a line and a dot."""
from softstone_icons.parts import *

LUCIDE = 'message-circle-warning'
CATEGORY = 'people'
TAGS = 'alert, report, error, problem'
STATUS = 'approved'


def draw():
    bubble = body([(1.2, 2, 9), (22.8, 2, (9, 8)), (22.8, 18.8, (8, 9)), (9, 18.8, 2), (1.2, 23.4, (1.4, 1.6))])
    return Icon(bubble, line((12, 5.6), (12, 10.2)), dot(12, 13.7))
