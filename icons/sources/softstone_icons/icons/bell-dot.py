"""The bell with the light of message-square-dot at its upper right corner. The dome keeps away from it."""
from softstone_icons.parts import *

LUCIDE = 'bell-dot'
CATEGORY = 'things'
TAGS = 'new notification, unread, alert, news'
STATUS = 'approved'


def draw():
    return Icon(bell(), over(body(round_form(18.7, 5.2, 3.9)), gap=1.8))
