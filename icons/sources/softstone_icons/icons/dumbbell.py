"""A bar between two wide weights, laid on a slant. Its ends look out behind them."""
from softstone_icons.parts import *

LUCIDE = 'dumbbell'
CATEGORY = 'life'
TAGS = 'fitness, gym, workout, exercise, weight'
STATUS = 'approved'


def draw():
    def half(k):
        parts = [body(box(2.6, 5.2, 9.4, 18.8, 2.6)), line((.5, 12), (3.8, 12), ink=True)]
        for p in parts:
            p.points = turn(turn(p.points, 180 * k), -45)
        return parts
    return Icon(half(0), half(1), line(*turn([(8.6, 12), (15.4, 12)], -45), ink=True))
