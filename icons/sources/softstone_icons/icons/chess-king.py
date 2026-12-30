"""Two round shoulders under a cross. All six pieces stand on
one foot, which white parts from the piece when filled."""
from softstone_icons.parts import *

LUCIDE = 'chess-king'
CATEGORY = 'life'
TAGS = 'game, piece, board, strategy, cross, royal, checkmate'
STATUS = 'approved'


def draw():
    apart = seam((4, 19.2), (20, 19.2))
    foot = line((3.8, 21.8), (20.2, 21.8), filled=((3.8, 21.5), (20.2, 21.5)), heavy=2.6, ink=True)
    return Icon(
        body(mirror([(7, 22.6), (1.8, 14.6, (4, 4)), (2, 7, (4, 4.2)), (8.6, 6.8, 2), (12, 9.4, .8)])),
        line((12, 1), (12, 10.4), ink=True), line((8.8, 3.9), (15.2, 3.9), ink=True), apart, foot,
    )
