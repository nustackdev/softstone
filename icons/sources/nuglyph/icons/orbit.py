"""A round body, two halves of its orbit, each one bend, and a small body in each gap."""
from nuglyph.parts import *

LUCIDE = 'orbit'
CATEGORY = 'things'
TAGS = 'planet, space, solar system, satellite, revolve'
STATUS = 'draft'


def draw():
    half = [(3, 14.2), (3, 3, 10.4), (14.2, 3)]
    near = [(3.2, 14.2), (3.2, 3.2, 10.2), (14.2, 3.2)]     # heavier to the inside
    return Icon(
        body(round_form(12, 12, 4)),
        [[line(*turn(half, a), heavy=2.4, filled=turn(near, a)),
          dot(*turn([(19.4, 4.6)], a)[0], 2.5)] for a in (0, 180)],
    )
