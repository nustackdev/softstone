"""Four stops on one way."""
from softstone_icons.parts import *

LUCIDE = 'waypoints'
CATEGORY = 'code'
TAGS = 'route, path, graph, steps'
STATUS = 'approved'


def draw():
    r = 3.2
    stops = (10.4, 4.3), (4.3, 12), (19.7, 12), (13.6, 19.7)
    return Icon(
        [line(a, b) for a, b in zip(stops, stops[1:])],
        [[clear(round_form(x, y, r - 1)), body(round_form(x, y, r))] for x, y in stops],
    )
