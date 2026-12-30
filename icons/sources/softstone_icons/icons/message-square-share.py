"""The bubble of `message-square` with the arrow of square-arrow-out-up-right.
Its lower right bend is smaller, so the side below the arrow ends straight."""
from softstone_icons.parts import *

LUCIDE = 'message-square-share'
CATEGORY = 'people'
TAGS = 'forward, send, export, link'
STATUS = 'approved'


def draw():
    bubble = body([(1.5, 1.5, FIRM), (22.5, 1.5, FIRM), (22.5, 19.2, 4), (6.8, 19.2, 1.6), (1.5, 23.4, 1.2)])
    arrow_out = [line((13, 11), (21.1, 2.9)), line((13.7, 2.5), (21.5, 2.5, 2.4), (21.5, 10.3))]
    for part in arrow_out:      # it grows inwards
        part.more.update(ink=True, heavy=2.8, filled=move(part.points, -.4, .4))
    return Icon(bubble, clear(box(10.2, 0, 24, 13.8, 0, 0, 0, 3)), arrow_out)
