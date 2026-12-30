"""The person of `user-plus`, one shoulder comes down round the lens of `file-search`."""
from softstone_icons.parts import *

LUCIDE = 'user-search'
CATEGORY = 'people'
TAGS = 'find person, look up member, people search'
STATUS = 'approved'


def bust():
    """a body beside a tool: one shoulder comes down round the tool"""
    return [body([(1, 13.4, (7.6, 5.4)), (10.9, 13.4, (3.8, 4.4)), (10.9, 22.8, 1.5), (1, 22.8, 1.5)]),
            opening(box(3, 20.1, 16, 25, 0)), opening(box(6, 17.6, 16, 25, 0))]


def draw():
    x, y, r = 16.5, 16.5, 3
    edge = r * REACH / math.sqrt(2)
    return Icon(
        head(7.6, 6.4, 4.6, 5.1), bust(),
        line(*round_form(x, y, r), closed=True, ink=True), line((x + edge, y + edge), (x + 6, y + 6), ink=True),
    )
