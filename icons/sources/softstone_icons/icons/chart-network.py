"""The axes of the other charts and one node that reaches three others. They are
dots, a hole in them would close."""
from softstone_icons.parts import *

LUCIDE = 'chart-network'
CATEGORY = 'media'
TAGS = 'graph, nodes, relations, links, topology'
STATUS = 'approved'


def draw():
    hub, nodes = (14, 10.6), ((8.4, 16), (10.4, 4.6), (20.8, 7.6))
    return Icon(line((2.5, 2), (2.5, 21.5, 4), (22, 21.5)),
                [line(hub, n, heavy=2) for n in nodes], [dot(x, y, 2.1) for x, y in (hub, *nodes)], sign=True)
