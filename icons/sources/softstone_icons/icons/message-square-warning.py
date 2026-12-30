"""The bubble of `message-square` with a line and a dot."""
from softstone_icons.parts import *

LUCIDE = 'message-square-warning'
CATEGORY = 'people'
TAGS = 'alert, report, error, problem'
STATUS = 'approved'


def draw():
    bubble = body([(1.5, 1.5, FIRM), (22.5, 1.5, FIRM), (22.5, 19.2, 6.4), (6.8, 19.2, 1.6), (1.5, 23.4, 1.2)])
    return Icon(bubble, line((12, 5.7), (12, 10.7)), dot(12, 14.2))
