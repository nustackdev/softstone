"""A cut stone from the side: its crown, and the facet below it. Filled, the same lines part it into its facets."""
from softstone_icons.parts import *

LUCIDE = 'gem'
CATEGORY = 'life'
TAGS = 'diamond, jewel, premium, precious'
STATUS = 'approved'


def draw():
    return Icon(
        body([(6, 2.4, 2.2), (18, 2.4, 2.2), (23.6, 10, 2.4), (12, 23.4, 3.4), (.4, 10, 2.4)]),
        line((3, 9), (21, 9), filled=((2.4, 8.2), (21.6, 8.2))),
        line((7.3, 9), (12, 16.4, 1.5), (16.7, 9), filled=((6.6, 8.2), (12, 17, 1.5), (17.4, 8.2))),
    )
