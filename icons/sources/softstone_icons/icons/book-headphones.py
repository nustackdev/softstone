"""The closed book with `headphones` on its cover. The cups are solid."""
from softstone_icons.parts import *

LUCIDE = 'book-headphones'
CATEGORY = 'writing'
TAGS = 'audiobook, listen, sound, story'
STATUS = 'approved'


def draw():
    cups = [dot(8.7, 12), dot(15.3, 12)]
    cups[0].points = box(7.2, 10.3, 10.4, 14.3, .3, 1.2, 1.4, 1.6)
    cups[1].points = box(13.6, 10.3, 16.8, 14.3, 1.2, .3, 1.6, 1.4)
    return Icon(
        body(box(3.5, 1.5, 20.5, 22.5, 6, FIRM, 1.4, 6)),
        line((20.5, 17), (4.5, 17, 3), (4.5, 20), filled=((20.5, 17), (7, 17))),
        opening(box(17.6, 18, 23, 20.5, 0)),
        line((8.2, 11.6), (8.2, 6.1, (4.6, 3.8)), (15.8, 6.1, (3.8, 4.6)), (15.8, 11.6)), cups,
    )
