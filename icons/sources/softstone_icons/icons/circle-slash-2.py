"""The sign for a diameter: a ring, and a slash that runs out on both sides. Inside the ring it is `circle-slash`."""
from softstone_icons.parts import *

LUCIDE = 'circle-slash-2'
CATEGORY = 'status'
TAGS = 'diameter, average, empty set, null, none'
STATUS = 'approved'


def draw():
    return Icon(line(*round_form(12, 12, 8.5), closed=True), line((2.1, 21.9), (21.9, 2.1)), sign=True)
