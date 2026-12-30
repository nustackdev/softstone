"""Half a slice of a true round fruit with its peel and three wedges, laid at a slant."""
from softstone_icons.parts import *

LUCIDE = 'citrus'
CATEGORY = 'life'
TAGS = 'fruit, orange, lemon, lime, vitamin, juice'
STATUS = 'approved'
CURVE = 'a slice is cut from a round fruit, with our curve it is a melon'


def draw():
    x, y = 13.8, 10.2

    def ray(angle, far):
        return x + far * math.cos(math.radians(angle)), y + far * math.sin(math.radians(angle))

    return Icon(
        body([(*ray(225, 12.43), 1.3), (*ray(45, 12.43), 1.3), arc(x, y, 12.2, 56, 214)]),
        line(arc(x, y, 7.7, 45, 225)),
        [line(ray(a, 1.6), ray(a, 7.7)) for a in (107, 163)],
    )
