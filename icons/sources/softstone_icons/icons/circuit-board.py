"""A board with two contacts, each with a trace that bends once. Filled, only the upper trace runs out at the edge: two
would cut the board to an S."""
from softstone_icons.parts import *

LUCIDE = 'circuit-board'
CATEGORY = 'code'
TAGS = 'pcb, electronics, hardware, traces'
STATUS = 'approved'


def draw():
    trace = [(8.2, 8.4), (16.5, 8.4, 3.4), (16.5, 1.5)]
    return Icon(
        square(),
        dot(8.2, 8.4, 2.6), dot(15.8, 15.6, 2.6),
        line(*trace), line(*turn(trace, 180), filled=((15.8, 15.6), (7.5, 15.6, 2.8), (7.5, 18.7))),
    )
