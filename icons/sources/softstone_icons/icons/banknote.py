"""A flat note with a round seal and a spot at each side."""
from softstone_icons.parts import *

LUCIDE = 'banknote'
CATEGORY = 'life'
TAGS = 'money, cash, bill, payment, currency'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1, 4.5, 23, 19.5, FIRM, FIRM, 5, FIRM)),
        line(*round_form(12, 12, 2.6), closed=True),
        dot(5.7, 12, 1.1), dot(18.3, 12, 1.1),
    )
