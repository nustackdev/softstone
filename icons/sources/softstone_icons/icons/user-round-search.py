"""The round person of `user-round-cog`, the arch comes down round the lens of `user-search`."""
from softstone_icons.parts import *

LUCIDE = 'user-round-search'
CATEGORY = 'people'
TAGS = 'find person, look up member, people search'
STATUS = 'approved'


def bust():
    """a round body beside a tool: the arch comes down round the tool"""
    return [body([(2.2, 13.2, (7.6, 4.6)), (9.9, 13.2, (2.9, 6.2)), (10.9, 22.8, 1.5), (1, 22.8, 1.5)]),
            opening([(3.4, 20.1), (16, 20.1), (16, 25), (2.7, 25)]), opening(box(6, 17.6, 16, 25, 0))]


def draw():
    x, y, r = 16.5, 16.5, 3
    edge = r * REACH / math.sqrt(2)
    return Icon(
        head(7.6, 6.5, 4.9, 4.9), bust(),
        line(*round_form(x, y, r), closed=True, ink=True), line((x + edge, y + edge), (x + 6, y + 6), ink=True),
    )
