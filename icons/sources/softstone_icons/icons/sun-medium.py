"""The sun with short rays, between sun-dim and sun."""
from softstone_icons.parts import *

LUCIDE = 'sun-medium'
CATEGORY = 'things'
TAGS = 'brightness, medium light, day'
STATUS = 'approved'


def draw():
    rays = [((12, 2.2), (12, 5.2)), ((12, 1.8), (12, 4.7))]
    return Icon(body(round_form(12, 12, 4.8)), [line(*turn(rays[k % 2], 45 * k)) for k in range(8)])
