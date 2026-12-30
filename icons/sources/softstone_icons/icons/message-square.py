"""A sheet with a short tail at its firm left side."""
from softstone_icons.parts import *

LUCIDE = 'message-square'
CATEGORY = 'people'
TAGS = 'chat, comment, talk, reply'
STATUS = 'approved'


def draw():
    return Icon(body([(1.5, 1.5, FIRM), (22.5, 1.5, FIRM), (22.5, 19.2, 6.4), (6.8, 19.2, 1.6), (1.5, 23.4, 1.2)]))
