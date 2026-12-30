"""The waves of wifi, a little higher. The largest is whole, the others make room for the pen of file-pen. No dot,
as in lucide."""
from softstone_icons.parts import *

LUCIDE = 'wifi-pen'
CATEGORY = 'code'
TAGS = 'edit network, rename, wireless, change'
STATUS = 'approved'


def draw():
    w, long, x, y = 2.85, 12.8, 12.2, 22.6    # half the width of the pen, its length, its point
    pen = [(-.6, 0, 0), (5.8, -w, 1.2), (long, -w, 1.9), (long, w, 1.9), (5.8, w, 1.2)]
    white = grow(pen, -LINE)
    white[0][2] = .5
    pen, white = (turn(move(p, x, y), -45, x, y) for p in (blunt(pen, 0, 1.3), white))
    return Icon(
        line((7.6, 15.2), (12, 12, 5.4), (16.4, 15.2), heavy=2.4),
        clear([(10.8, 9.6), (27, 9.6), (27, 16.6), (13.4, 16.6)]),
        line((4.2, 11.9), (12, 6.6, 9.4), (19.8, 11.9), heavy=2.4),
        clear([(19.1, 3.6), (27, 3.6), (27, 14), (14.5, 14), (14.5, 12.6)]),
        line((1.5, 8), (12, 1.3, 12.3), (22.5, 8), filled=((1.7, 8.1), (12, 1.5, 12.1), (22.3, 8.1)), heavy=2.4),
        body(pen, white=white),
    )
