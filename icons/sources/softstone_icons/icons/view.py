"""The eye of scan-eye between two long brackets."""
from softstone_icons.parts import *

LUCIDE = 'view'
CATEGORY = 'layout'
TAGS = 'look, show, preview, see'
STATUS = 'approved'


def draw():
    lid = [(3.3, 12, 2), (8.4, 6.4, (4.9, 3.6)), (15.6, 6.4, (3.6, 4.9)),
           (20.7, 12, 2), (15.6, 17.6, (4.9, 3.6)), (8.4, 17.6, (3.6, 4.9))]
    bracket = [(3, 7), (3, 3, 3.4), (21, 3, 3.4), (21, 7)]
    return Icon(line(*bracket), line(*turn(bracket, 180)), body(lid), dot(12, 12, 1.5), sign=True)
