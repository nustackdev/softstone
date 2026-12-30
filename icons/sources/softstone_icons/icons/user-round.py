"""A head with equal sides, and shoulders that fall in one arch."""
from softstone_icons.parts import *

LUCIDE = 'user-round'
CATEGORY = 'people'
TAGS = 'person, account, profile, member'
STATUS = 'approved'


def draw():
    return Icon(
        head(12, 6.5, 5.3, 5.3),
        body(mirror([(2.6, 22.8, 1.5), (4.2, 13.3, (7.4, 7.8))])),
        opening([(5.1, 19.8), (18.9, 19.8), (19.78, 25), (4.22, 25)]),
    )
