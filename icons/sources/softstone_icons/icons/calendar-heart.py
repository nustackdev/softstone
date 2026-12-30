"""A calendar with the small `heart` of message-circle-heart in the clear corner."""
from softstone_icons.parts import *

LUCIDE = 'calendar-heart'
CATEGORY = 'people'
TAGS = 'date, anniversary, wedding, favourite day'
STATUS = 'approved'


def draw():
    heart = mirror([(12, 23.4, 3.6), (1.1, 12, (8, 2.8)), (1, 4.4, (4.7, 4)), (7.4, 2, (2.8, 3.2)), (12, 6.2, .9)])
    size = .5
    small = [(17.3 + (x - 12) * size, 17.4 + (y - 12.4) * size, tuple(size * b for b in bend) if isinstance(bend, tuple)
              else size * bend) for x, y, bend in heart]
    return Icon(month(), clear(box(10.2, 9, 27, 27, 0)), body(small))
