"""The bubble of `message-square` with the two marks of `quote`, small and solid in both states."""
from softstone_icons.parts import *

LUCIDE = 'message-square-quote'
CATEGORY = 'people'
TAGS = 'cite, testimonial, reply with quote'
STATUS = 'approved'


def draw():
    marks = []
    for x in (6.2, 12.8):
        marks.append(dot(x, 7))
        marks[-1].points = [(x, 6.2, 1.3), (x + 4.7, 6.2, 1.3), (x + 4.7, 14.6, (5, 2.6)), (x + .9, 14.6, .8),
                            (x + 2.2, 11, .4), (x, 11, 1.3)]
    bubble = body([(1.5, 1.5, FIRM), (22.5, 1.5, FIRM), (22.5, 19.2, 6.4), (6.8, 19.2, 1.6), (1.5, 23.4, 1.2)])
    return Icon(bubble, marks)
