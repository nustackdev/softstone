"""The person of `user-cog`, one shoulder comes down round the lock of `folder-lock`."""
from softstone_icons.parts import *

LUCIDE = 'user-lock'
CATEGORY = 'people'
TAGS = 'private account, locked, secure, blocked'
STATUS = 'approved'


def bust():
    """a body beside a tool: one shoulder comes down round the tool"""
    return [body([(1, 13.4, (7.6, 5.4)), (10.9, 13.4, (3.8, 4.4)), (10.9, 22.8, 1.5), (1, 22.8, 1.5)]),
            opening(box(3, 20.1, 16, 25, 0)), opening(box(6, 17.6, 16, 25, 0))]


def draw():
    return Icon(
        head(7.6, 6.4, 4.6, 5.1), bust(),
        body(box(13.4, 16.5, 22.6, 22.8, 1.6, 1.6, 2.4, 2.4)),
        line((15.7, 17), (15.7, 13.4, (2.4, 2.2)), (20.3, 13.4, (2.2, 2.4)), (20.3, 17), ink=True),
    )
