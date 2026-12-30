"""The round person of `user-round-cog`, the arch comes down round the key of `user-key`."""
from softstone_icons.parts import *

LUCIDE = 'user-round-key'
CATEGORY = 'people'
TAGS = 'access, permission, credentials, login'
STATUS = 'approved'


def bust():
    """a round body beside a tool: the arch comes down round the tool"""
    return [body([(2.2, 13.2, (7.6, 4.6)), (9.9, 13.2, (2.9, 6.2)), (10.9, 22.8, 1.5), (1, 22.8, 1.5)]),
            opening([(3.4, 20.1), (16, 20.1), (16, 25), (2.7, 25)]), opening(box(6, 17.6, 16, 25, 0))]


def draw():
    return Icon(
        head(7.6, 6.5, 4.9, 4.9), bust(),
        line(*round_form(17.4, 18.8, 3, 3.2), closed=True, ink=True),
        line((17.4, 15.6), (17.4, 7), ink=True), line((17.4, 9.8), (21.6, 9.8), ink=True),
    )
