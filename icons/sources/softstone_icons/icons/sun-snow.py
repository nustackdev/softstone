"""The left half of sun beside the right half of snowflake."""
from softstone_icons.parts import *

LUCIDE = 'sun-snow'
CATEGORY = 'things'
TAGS = 'air conditioning, heating, seasons, climate'
STATUS = 'approved'
ALLOWED = {'thick': 'the arms of the flake cross in one point'}


def draw():
    s = .92          # the flake at this size, its middle at (13.25, 12)
    arm, fork = [(12, 12), (12, 5.6)], [(8.8, 1.8), (12, 5.6), (15.2, 1.8)]

    def flake(points, k):
        return line(*[(13.25 + (x - 12) * s, 12 + (y - 12) * s) for x, y in turn(points, 60 * k)], ink=True)

    return Icon(
        body([(5.4, 7.2, (4.8, 3.9)), (10.2, 7.2, .85), (10.2, 16.8, .85), (5.4, 16.8, (3.9, 4.8))]),
        opening(box(7.4, 9.2, 11, 14.8, 0)),
        line((9, 1.2), (9, 5.2)), line((9, 18.8), (9, 22.8)), line((1, 12), (3.6, 12)),
        [line(*turn([(10, 1), (10, 4.7)], a, 10, 12)) for a in (-45, -135)],
        flake([(15.2, 1.8), (12, 5.6), (12, 18.4), (15.2, 22.2)], 0),
        [[flake(arm, k), flake(fork, k)] for k in (1, 2)],
    )
