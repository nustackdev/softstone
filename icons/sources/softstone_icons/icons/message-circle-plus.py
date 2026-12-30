"""The bubble of `message-circle` with a plus in the middle of its body."""
from softstone_icons.parts import *

LUCIDE = 'message-circle-plus'
CATEGORY = 'people'
TAGS = 'new chat, add, start conversation'
STATUS = 'approved'


def draw():
    bubble = body([(1.2, 2, 9), (22.8, 2, (9, 8)), (22.8, 18.8, (8, 9)), (9, 18.8, 2), (1.2, 23.4, (1.4, 1.6))])
    return Icon(bubble, plus_mark(12, 10.4, 4))
