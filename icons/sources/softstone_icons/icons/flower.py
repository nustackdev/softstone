"""Five petals in one form around an open middle."""
from softstone_icons.parts import *

LUCIDE = 'flower'
CATEGORY = 'things'
TAGS = 'plant, nature, bloom, garden'
STATUS = 'approved'


def draw():
    edge = []
    for k in range(5):
        edge += turn([(12 - 5.2, 3.2, (2.3, 2.8)), (12, .4, 3), (12 + 5.2, 3.2, (2.8, 2.3)), (12 + 4.35, 6.45, .9)],
                     72 * k, 12, 12.4)
    return Icon(body(edge), dot(12, 12.4, 1.7))
