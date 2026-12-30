"""A crown of three points, each with a ball. All six pieces stand on
one foot, which white parts from the piece when filled."""
from softstone_icons.parts import *

LUCIDE = 'chess-queen'
CATEGORY = 'life'
TAGS = 'game, piece, board, strategy, crown, royal'
STATUS = 'approved'
ALLOWED = {'thick': 'the points narrow to their balls, a white inside would be a splinter'}


def draw():
    apart = seam((4, 19.2), (20, 19.2))
    foot = line((3.8, 21.8), (20.2, 21.8), filled=((3.8, 21.5), (20.2, 21.5)), heavy=2.6, ink=True)
    return Icon(
        body(mirror([(6, 22.6), (3, 6.4, .6), (8.8, 12.6, 1), (12, 4, .6)]),
             white=mirror([(7.7, 20.8), (6.6, 13.9, .6), (7.8, 14, .6), (9.2, 16.1, .9), (12, 9.8, .7)])),
        dot(3.1, 6.6, 1.8, ink=True), dot(12, 3.2, 1.8, ink=True), dot(20.9, 6.6, 1.8, ink=True), apart, foot,
    )
