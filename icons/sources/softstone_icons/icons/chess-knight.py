"""The head of a horse from the side, with one ear and an eye. All six pieces stand on
one foot, which white parts from the piece when filled."""
from softstone_icons.parts import *

LUCIDE = 'chess-knight'
CATEGORY = 'life'
TAGS = 'game, piece, board, strategy, horse, jump'
STATUS = 'approved'


def draw():
    apart = seam((4, 19.2), (20, 19.2))
    foot = line((3.8, 21.8), (20.2, 21.8), filled=((3.8, 21.5), (20.2, 21.5)), heavy=2.6, ink=True)
    head = [(6.2, 22.6), (11.6, 14.4, 1.6), (7.4, 15.2, 2), (3, 12.4, 2), (7, 6, 1.8), (8, .8, 1.1), (12.4, 3, 1.6),
            (19.8, 3.4, (6, 9)), (17.7, 22.6)]
    return Icon(body(head), dot(11.2, 8.6), apart, foot)
