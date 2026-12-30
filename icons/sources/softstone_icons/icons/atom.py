"""Two orbits, circles seen from the side. They stay 2 thick when filled, the nucleus grows."""
from softstone_icons.parts import *

LUCIDE = 'atom'
CATEGORY = 'things'
TAGS = 'science, physics, react, nucleus'
STATUS = 'approved'
CURVE = 'an orbit is a circle seen from the side, with our curve it is a loop with corners'


def draw():
    return Icon(
        [line(*ellipse(12, 12, 13, 5.4, a), closed=True) for a in (45, -45)],
        dot(12, 12, 2.3), opening(round_form(12, 12, 2.7)), dot(12, 12, 1.9, ink=True),
    )
