"""One long free line in three swings. The loop lucide has at its end becomes a spot at 16."""
from nuglyph.parts import *

LUCIDE = 'line-squiggle'
CATEGORY = 'layout'
TAGS = 'draw, scribble, freehand, doodle'
STATUS = 'draft'


def draw():
    way = [(3.6, 4.6), (12.6, 1.6), (11.4, 8.2), (1.7, 11), (3.7, 20.8), (12.4, 18.4), (15.4, 6.8), (22.2, 7.8),
           (20.8, 22.2), (14.4, 21.2)]
    half = [math.dist(a, b) / 2 for a, b in zip(way, way[1:])]      # every bend runs into the next one
    bends = [(*p, (a, b)) for p, a, b in zip(way[1:-1], half, half[1:])]
    return Icon(line(way[0], *bends, way[-1], heavy=2.6), sign=True)
