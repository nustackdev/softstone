"""The paper plane of send, turned to the right."""
from softstone_icons.parts import *

LUCIDE = 'send-horizontal'
CATEGORY = 'people'
TAGS = 'paper plane, submit, message, share'
STATUS = 'approved'


def draw():
    shape = [(24, 0, 3), (14.8, 25, 3), (10.1, 13.9, 1.2), (-1, 9.2, 3)]
    white = grow(shape, -LINE)
    for k in (3, 1, 0):
        shape = blunt(shape, k, 2.6, 2.4)
    shape, white, fold = (move(turn(p, 45), -3.6, 0) for p in (shape, white, [(10.1, 13.9), (15.6, 8.4)]))
    return Icon(body(shape, white=white), line(*fold))
