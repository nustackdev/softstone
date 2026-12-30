"""The handset of `phone`, and an arrow that comes in to its middle."""
from softstone_icons.parts import *

LUCIDE = 'phone-incoming'
CATEGORY = 'people'
TAGS = 'incoming call, receive, answer, telephone'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    return Icon(
        body([
            (1.3, 1.3, 2.8), (8.2, 1.3, 2.4), (9.6, 8.2, 1.7), (6.9, 10.6, 1.3), (8.6, 15.4, 2.8), (13.4, 17.1, 1.3),
            (15.8, 14.4, 1.7), (22.7, 15.8, 2.4), (22.7, 22.7, 2.8), (1.3, 22.7, 16)]),
        line((21.7, 2.3), (13.4, 10.6), heavy=2.4), line((13, 4.4), (13, 11, .8), (19.6, 11), heavy=2.4),
    )
