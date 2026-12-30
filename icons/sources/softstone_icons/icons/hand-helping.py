"""An open hand that reaches out, palm up, with one finger over the others."""
from softstone_icons.parts import *

LUCIDE = 'hand-helping'
CATEGORY = 'people'
TAGS = 'give, help, offer, charity, support'
STATUS = 'approved'


def draw():
    return Icon(
        body([(1.2, 11.8, 1.2), (7.4, 5.6, 2.8), (17, 5.6, (3, 1.5)), (16.8, 7.9, 0.6),
              (20, 4.7, 1.9), (23.5, 9.4, 1.9), (16.6, 16.9, 3.2), (10.2, 16.4, 1.4), (7.8, 18.6, 1.2)]),
        line((10.4, 10.8), (16, 10.8, 2.6), (16, 7.0)),
    )
