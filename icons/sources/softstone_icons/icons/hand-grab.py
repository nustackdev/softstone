"""Four round knuckles of uneven height, a round thumb and a bowl of a palm. When filled the cuts between the fingers
are short and lie on whole pixels at 16."""
from softstone_icons.parts import *

LUCIDE = 'hand-grab'
CATEGORY = 'layout'
TAGS = 'drag, hold, grip, move'
STATUS = 'approved'
CURVE = 'knuckles are small and round, with our curve they become battlements'


def dip(a, b):
    """where the round tops of two fingers next to each other cross, as an angle of each"""
    apart = math.dist(a, b)
    lean, half = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])), math.degrees(math.acos(apart / 6))
    return lean - half, lean + 180 + half


def draw():
    fingers = [(8, 9), (12, 7.9), (16, 8.8), (20, 10.6)]       # the middles of the round tops, 3 outside and 1 inside
    dips = [dip(a, b) for a, b in zip(fingers, fingers[1:])]
    starts, stops = [180, *(b for _, b in dips)], [*(a + 360 for a, _ in dips), 360]
    tops = [arc(x, y, 3, start, stop) for (x, y), start, stop in zip(fingers, starts, stops)]
    shape = [arc(10, 13.8, 9, 90, 180), arc(4, 13.8, 3, 180, 289.5), *tops, arc(14, 13.8, 9, 0, 90)]
    white = [arc(10, 13.8, 7, 90, 180), arc(4, 13.8, 1, 180, 360), (5, 14.4), (7, 14.4)]
    for (x, y), after in zip(fingers, [*fingers[1:], None]):
        low = max(y, after[1]) + .3 if after else y
        white += [arc(x, y, 1, 180, 360)] + ([(x + 1, low), (x + 3, low)] if after else [])
    white.append(arc(14, 13.8, 7, 0, 90))
    cuts = [line((x, y), (x, 12), filled=((moved, y - 1), (moved, 10.5)), heavy=1.5)
            for x, y, moved in ((10, 7.3, 9.75), (14, 7.2, 14.25), (18, 8.3, 18.75))]
    return Icon(body(shape, white=white), cuts, line((6, 12.4), (6, 15.6), ink=True))
