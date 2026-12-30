"""The eyes, ears and antenna of bot on the bubble of message-square."""
from softstone_icons.parts import *

LUCIDE = 'bot-message-square'
CATEGORY = 'code'
TAGS = 'chatbot, agent, assistant, ai, chat'
STATUS = 'approved'


def draw():
    return Icon(
        body([(3.5, 6, FIRM), (20.5, 6, FIRM), (20.5, 19, 5.4), (8.4, 19, 1.6), (3.5, 23.2, 1.2)]),
        line((12, 7), (12, 2.2, 2), (7.6, 2.2), ink=True),
        line((1.2, 12.2), (4.5, 12.2), ink=True),
        line((19.5, 12.2), (22.8, 12.2), ink=True),
        line((9, 10.8), (9, 14.2)),
        line((15, 10.8), (15, 14.2)),
    )
