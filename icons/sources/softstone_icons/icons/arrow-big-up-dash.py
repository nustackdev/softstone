"""A broad arrow up, its shaft cut short, and a dash behind it. One body, its tip as soft as our triangles."""
from softstone_icons.parts import *

LUCIDE = 'arrow-big-up-dash'
CATEGORY = 'arrows'
TAGS = 'raise, vote, shift key, capital, caps lock'
STATUS = 'approved'


def draw():
    sharp = [(12, .1, 5.6), (24.9, 12.6), (15.8, 12.6, .7), (15.8, 17.2, 2),
             (8.2, 17.2, 2), (8.2, 12.6, .7), (-.9, 12.6)]
    right = [(22.2, 9.98, (3, 1)), (22.2, 12.6, (1.7, 2.2))]      # the wings end blunt, their white in one point
    left = [(1.8, 12.6, (2.2, 1.7)), (1.8, 9.98, (1, 3))]
    form = [sharp[0], *right, *sharp[2:6], *left]
    dash, heavier = [turn([(8.2, y), (15.8, y)], 0) for y in (21, 20.6)]
    return Icon(body(turn(form, 0), white=grow(turn(sharp, 0), -LINE)), line(*dash, filled=heavier, heavy=2.8))
