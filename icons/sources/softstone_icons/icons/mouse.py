"""A tall pill with its wheel, round by nature."""
from softstone_icons.parts import *

LUCIDE = 'mouse'
CATEGORY = 'layout'
TAGS = 'device, scroll, click, wheel'
STATUS = 'approved'


def draw():
    pill = box(4.3, 1.2, 19.7, 22.8, (9.6, 7.7), (7.7, 9.6), (9.6, 7.7), (7.7, 9.6))
    return Icon(body(pill), line((12, 5.6), (12, 10)))
