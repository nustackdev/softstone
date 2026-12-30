"""A round head on a sheet with a calm wave below, and two eyes."""
from softstone_icons.parts import *

LUCIDE = 'ghost'
CATEGORY = 'life'
TAGS = 'halloween, spooky, haunted, hidden'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(12, 23.2, 1.2), (9.2, 20.6, 1.2), (6.3, 23.2, 1.2), (3.4, 20.6, .9), (3.4, 1.2, (8.6, 9.6))])),
        dot(8.8, 10.4, 1.5, 1.9), dot(15.2, 10.4, 1.5, 1.9),
    )
