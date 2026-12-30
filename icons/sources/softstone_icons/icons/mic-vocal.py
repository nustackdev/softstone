"""A hand microphone: a round head, a handle, and its cable."""
from softstone_icons.parts import *

LUCIDE = 'mic-vocal'
CATEGORY = 'media'
TAGS = 'sing, karaoke, voice, record, speak'
STATUS = 'approved'


def draw():
    head = [(6.5, 0, (5, 5.4)), (17.5, 0, (5.4, 5)), (17.5, 9.6, 3), (6.5, 9.6, 3)]
    grip = [(8.4, 7.6, .3), (15.6, 7.6, .3), (14.8, 19, 1.4), (9.2, 19, 1.4)]
    head, grip = (move(turn(form, 40), -.1, .3) for form in (head, grip))
    return Icon(
        line((7.6, 17.3), (3.9, 21.7, 2.6), (15.5, 21.7), ink=True),
        body(grip), clear(head), body(head), seam(*turn([(5, 9.6), (19, 9.6)], 40)),
    )
