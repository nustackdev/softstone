"""A pointed mitre with a slant cut and a knob. All six pieces stand on
one foot, which white parts from the piece when filled."""
from softstone_icons.parts import *

LUCIDE = 'chess-bishop'
CATEGORY = 'life'
TAGS = 'game, piece, board, strategy, mitre, church'
STATUS = 'approved'


def draw():
    apart = seam((4, 19.2), (20, 19.2))
    foot = line((3.8, 21.8), (20.2, 21.8), filled=((3.8, 21.5), (20.2, 21.5)), heavy=2.6, ink=True)
    return Icon(
        body(mirror([(7.6, 22.6), (3.6, 14, (4.4, 5)), (12, 1.8, (7, 1.6))])),
        dot(12, 2.8, 1.7, ink=True),
        line((17.6, 7), (12.6, 12)), apart, foot,
    )
