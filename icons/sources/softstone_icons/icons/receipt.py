"""A slip with a torn lower edge and the dollar sign of softstone display."""
from softstone_icons.parts import *

LUCIDE = 'receipt'
CATEGORY = 'life'
TAGS = 'bill, invoice, payment, purchase, dollar'
STATUS = 'approved'


def draw():
    s = [(15.9, 7.2), (8.3, 7.2, (3.2, 1.9)), (8.3, 10.9, (1.9, 3.2)), (15.7, 10.9, (3.2, 1.9)),
         (15.7, 14.6, (1.9, 3.2)), (8, 14.6)]
    return Icon(
        body([(3, 1.2, FIRM), (21, 1.2, FIRM), (21, 20.8, .9), (18, 23.2, 1), (15, 20.8, 1), (12, 23.2, 1),
              (9, 20.8, 1), (6, 23.2, 1), (3, 20.8, .9)]),
        line(*s), line((12, 4.8), (12, 7.2)), line((12, 14.6), (12, 17)),
    )
