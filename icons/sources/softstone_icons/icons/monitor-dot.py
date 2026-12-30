"""The monitor with an open corner for the light of message-square-dot."""
from softstone_icons.parts import *

LUCIDE = 'monitor-dot'
CATEGORY = 'media'
TAGS = 'screen, desktop, status, online, recording, notification'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 3, 22.5, 17.5, FIRM)), line((12, 16.5), (12, 21.5), ink=True), line((7.5, 21.5), (16.5, 21.5)),
        clear(box(12.6, -3, 27, 11.4, 0, 0, 0, 4.5)), body(round_form(18.6, 5.4, 4.1)),
    )
