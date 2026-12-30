"""A round body and eight long rays. The slanted ones start further out, where our round form is wider."""
from softstone_icons.parts import *

LUCIDE = 'sun'
CATEGORY = 'things'
TAGS = 'light mode, day, bright, weather'
STATUS = 'approved'


def draw():
    rays = [((12, 1), (12, 5.2)), ((12, .8), (12, 4.7))]
    return Icon(body(round_form(12, 12, 4.8)), [line(*turn(rays[k % 2], 45 * k)) for k in range(8)])
