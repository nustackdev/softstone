"""The bubble of `message-square` with two lines of text."""
from softstone_icons.parts import *

LUCIDE = 'message-square-text'
CATEGORY = 'people'
TAGS = 'comment, note, chat, sms'
STATUS = 'approved'


def draw():
    bubble = body([(1.5, 1.5, FIRM), (22.5, 1.5, FIRM), (22.5, 19.2, 6.4), (6.8, 19.2, 1.6), (1.5, 23.4, 1.2)])
    return Icon(bubble, line((6.5, 8.2), (17.5, 8.2)), line((6.5, 12.7), (13.2, 12.7)))
