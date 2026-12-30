"""Off: the ear, struck through. The lower grains lean on the slash, the white runs along its upper side only."""
from softstone_icons.parts import *

LUCIDE = 'wheat-off'
CATEGORY = 'things'
TAGS = 'gluten free, no grain, diet, allergy'
STATUS = 'approved'
ALLOWED = {'thick': 'two grains and the stalk meet in one node'}


def draw():
    grain = [(0, 0, .5), (-5.8, -4, (6.2, 5.8)), (-1, -9.4, .8), (4.2, -4.8, (5.8, 5.6))]
    parts = [line((2, 22), (17.4, 6.6), ink=True)]
    for x in (5.8, 12.85):
        up = [(x + a, 24 - x + b, r) for a, b, r in grain]
        parts += [body(up), body([(24 - b, 24 - a, r) for a, b, r in up[::-1]])]
    parts += [body([(16.8, 7.2, .5), (16.4, 1, (5.8, 5.4)), (22.9, 1.1, .8), (23, 7.6, (5.4, 5.8))])]
    return Icon(
        parts,
        clear([(0, 0), (24, 24), (26.05, 21.95), (2.05, -2.05)]),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
