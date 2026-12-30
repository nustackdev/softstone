"""A tower with three merlons. All six pieces stand on
one foot, which white parts from the piece when filled."""
from softstone_icons.parts import *

LUCIDE = 'chess-rook'
CATEGORY = 'life'
TAGS = 'game, piece, board, strategy, castle, tower'
STATUS = 'approved'
ALLOWED = {'thick': 'the merlons are solid, too small for a white inside'}


def draw():
    apart = seam((4, 19.2), (20, 19.2))
    foot = line((3.8, 21.8), (20.2, 21.8), filled=((3.8, 21.5), (20.2, 21.5)), heavy=2.6, ink=True)
    shape = mirror([(6, 22.6), (7.4, 12.4, 1), (4.6, 9.8, 1.6), (4.6, 2.6, 1), (8, 2.6, .6), (8, 5.6, .4),
                    (10.4, 5.6, .4),
                    (10.4, 2.6, .6)])
    white = mirror([(8, 20.8), (9.5, 11.7, 1), (6.6, 9, .7), (6.6, 7.6, .7)])
    return Icon(body(shape, white=white), apart, foot)
