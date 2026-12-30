"""Off: the lower half of bot leans on the slash and keeps its eye. The white runs along the upper side only."""
from softstone_icons.parts import *

LUCIDE = 'bot-off'
CATEGORY = 'code'
TAGS = 'no robot, agent disabled, assistant, ai'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(3.5, 7.5, 20.5, 21, FIRM, FIRM, 1.2, 5.4)),        # lower right it ends under the slash
        line((12, 8.5), (12, 3.2, 2), (8.6, 3.2), ink=True),
        line((1.2, 13.8), (4.5, 13.8), ink=True),
        line((19.5, 13.8), (22.8, 13.8), ink=True),
        line((8.6, 13.4), (8.6, 16.8)),
        clear([(0, 0), (24, 24), (25.9, 22.1), (1.9, -1.9)]), clear(box(17, 14.8, 23, 18.4, 0)),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
