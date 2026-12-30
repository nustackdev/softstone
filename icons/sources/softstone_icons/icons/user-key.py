"""The person of `user-cog`, one shoulder comes down round a `key` that stands on its bow."""
from softstone_icons.parts import *

LUCIDE = 'user-key'
CATEGORY = 'people'
TAGS = 'access, permission, credentials, login'
STATUS = 'approved'


def bust():
    """a body beside a tool: one shoulder comes down round the tool"""
    return [body([(1, 13.4, (7.6, 5.4)), (10.9, 13.4, (3.8, 4.4)), (10.9, 22.8, 1.5), (1, 22.8, 1.5)]),
            opening(box(3, 20.1, 16, 25, 0)), opening(box(6, 17.6, 16, 25, 0))]


def draw():
    return Icon(
        head(7.6, 6.4, 4.6, 5.1), bust(),
        line(*round_form(17.4, 18.8, 3, 3.2), closed=True, ink=True),
        line((17.4, 15.6), (17.4, 7), ink=True), line((17.4, 9.8), (21.6, 9.8), ink=True),
    )
