"""Two bubbles of message-square, the second behind the first and turned the other way.
The corners of the rear one are smaller than FIRM: both its open ends run straight."""
from softstone_icons.parts import *

LUCIDE = 'messages-square'
CATEGORY = 'people'
TAGS = 'chat, conversation, discussion, talk'
STATUS = 'approved'


def draw():
    return Icon(
        body([(8, 8, FIRM), (22.5, 8, 3), (22.5, 23.2, 1.2), (17.6, 19.6, 1.4), (8, 19.6, 3.4)]),
        over(body([(1.5, 1.5, FIRM), (16, 1.5, FIRM), (16, 12.8, 5), (6.4, 12.8, 1.4), (1.5, 16.4, 1.2)]), gap=GAP),
    )
