"""A flat board with a notch for the nose."""
from softstone_icons.parts import *

LUCIDE = 'rectangle-goggles'
CATEGORY = 'status'
TAGS = 'vr, headset, virtual reality, mask, ski'
STATUS = 'approved'


def draw():
    return Icon(body([(1.5, 5, FIRM), (22.5, 5, FIRM), (22.5, 19, 4.4), (15.6, 19, (2.4, 2.6)), (12, 13, 2),
                      (8.4, 19, (2.6, 2.4)), (1.5, 19, 4.4)]))
