"""Four keys that point to one middle."""
from softstone_icons.parts import *

LUCIDE = 'gamepad-directional'
CATEGORY = 'life'
TAGS = 'game, controller, d-pad, direction, cross'
STATUS = 'approved'


def draw():
    key = [(8.5, 1.2, 2), (15.5, 1.2, 2), (15.5, 7, 1.4), (12, 10.6, 1.2), (8.5, 7, 1.4)]
    return Icon([body(turn(key, 90 * k)) for k in range(4)])
