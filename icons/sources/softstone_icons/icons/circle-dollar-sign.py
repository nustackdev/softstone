"""The dollar of `receipt` in a round body: a coin."""
from softstone_icons.parts import *

LUCIDE = 'circle-dollar-sign'
CATEGORY = 'status'
TAGS = 'money, coin, price, payment, currency'
STATUS = 'approved'


def draw():
    s = [(15.9, 8.3), (8.3, 8.3, (3.2, 1.9)), (8.3, 12, (1.9, 3.2)), (15.7, 12, (3.2, 1.9)),
         (15.7, 15.7, (1.9, 3.2)), (8, 15.7)]
    return Icon(circle(), line(*s), line((12, 5.5), (12, 8.3)), line((12, 15.7), (12, 18.5)))
