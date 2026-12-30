"""A round head on a stem that widens to the foot. All six pieces stand on
one foot, which white parts from the piece when filled."""
from softstone_icons.parts import *

LUCIDE = 'chess-pawn'
CATEGORY = 'life'
TAGS = 'game, piece, board, strategy, small, soldier'
STATUS = 'approved'


def draw():
    apart = seam((4, 19.2), (20, 19.2))
    foot = line((3.8, 21.8), (20.2, 21.8), filled=((3.8, 21.5), (20.2, 21.5)), heavy=2.6, ink=True)
    return Icon(
        body(mirror([(5.6, 22.6), (9, 16.4, 4), (9, 10.6)])), clear(round_form(12, 8, 4.8, 4.7)),
        body(round_form(12, 8, 4.8, 4.7)), apart, foot,
    )
