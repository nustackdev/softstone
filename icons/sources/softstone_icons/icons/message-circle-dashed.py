"""The ring of `message-circle` in seven dashes and a whole tail. Every end is square to its dash."""
from softstone_icons.parts import *

LUCIDE = 'message-circle-dashed'
CATEGORY = 'people'
TAGS = 'draft, pending, empty chat, placeholder'
STATUS = 'approved'


def draw():
    frame = grow([(1.2, 2, 9), (22.8, 2, (9, 8)), (22.8, 18.8, (8, 9)), (9, 18.8, 2), (1.2, 23.4, .3)], -LINE / 2)
    gaps = [[(5.2, 15.4), (-0.8, 15.4), (-0.8, 12.9), (5.2, 12.9)],
            [(5.3, 8.8), (-0.7, 8.2), (0.1, 4.9), (5.6, 7.1)],
            [(6.8, 6.3), (5.4, 0.4), (8.4, 0.0), (8.7, 6.0)],
            [(13.0, 6.0), (13.0, 0.0), (15.7, 0.0), (15.4, 6.0)],
            [(18.2, 6.5), (21.3, 1.4), (24.1, 4.8), (18.5, 7.0)],
            [(18.8, 10.3), (24.8, 10.3), (24.7, 13.1), (18.7, 12.5)],
            [(18.2, 14.2), (21.8, 19.0), (18.2, 20.5), (17.1, 14.6)],
            [(13.3, 14.8), (13.3, 20.8), (10.9, 20.8), (10.7, 14.8)]]
    return Icon(line(*frame, closed=True), [clear(gap) for gap in gaps], sign=True)
