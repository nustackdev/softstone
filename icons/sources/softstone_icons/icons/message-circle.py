"""Wider than tall, the firm left side runs down into the tail."""
from softstone_icons.parts import *

LUCIDE = 'message-circle'
CATEGORY = 'people'
TAGS = 'chat, talk, comment, speech'
STATUS = 'approved'


def draw():
    return Icon(body([(1.2, 2, 9), (22.8, 2, (9, 8)), (22.8, 18.8, (8, 9)), (9, 18.8, 2), (1.2, 23.4, (1.4, 1.6))]))
