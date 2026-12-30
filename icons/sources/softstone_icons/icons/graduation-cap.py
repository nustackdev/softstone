"""A flat board on a cap, with a tassel at its right corner."""
from softstone_icons.parts import *

LUCIDE = 'graduation-cap'
CATEGORY = 'life'
TAGS = 'school, education, study, university, learn'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(5, 9, 19, 21, 0, 0, (5, 5.4), (5.4, 5))),
        over(body([(.1, 9.2, 2.6), (12, 3, (5, 5)), (23.9, 9.2, 2.6), (12, 15.4, (5, 5))])),
        line((21.5, 9.4), (21.5, 17), ink=True),
    )
