"""The suit of a playing card: a heart upside down on a flared foot."""
from softstone_icons.parts import *

LUCIDE = 'spade'
CATEGORY = 'things'
TAGS = 'cards, suit, poker, game'
STATUS = 'approved'


def draw():
    foot = dot(12, 20)
    foot.points = [(11, 16, .4), (13, 16, .4), (13.1, 20, 1.4), (15.8, 22.9, 1), (8.2, 22.9, 1), (10.9, 20, 1.4)]
    return Icon(foot, body(mirror([
        (12, 15.8, .9), (7.4, 20, (2.8, 2.8)), (1.4, 18, (3.4, 4)), (1.3, 10.4, (3.4, 7.4)), (12, .2, 3.2)])))
