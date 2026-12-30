"""A board under its open clapper, joined at the left."""
from softstone_icons.parts import *

LUCIDE = 'clapperboard'
CATEGORY = 'media'
TAGS = 'movie, film, scene, video, cinema'
STATUS = 'approved'
ALLOWED = {'thick': 'arm and board meet in the hinge'}


def draw():
    arm = turn(box(2, 6.1, 22, 11.6, 2.4, 2.4, 1.6, .3), -14, 2, 11.6)
    hinge = dot(5, 11)          # fills the point of the white between the two
    hinge.points = [(2.5, 11.3, 0), (7.6, 10, .3), (7.6, 11.9, .3), (2.5, 11.9, 0)]
    return Icon(
        body(arm), clear(box(0, 11.6, 24, 24, 0)), body(box(2, 11.4, 22.5, 22.5, .3, 1.6, 5, 5)), hinge,
        [line((x, 5.6 - .25 * x), (x + 2.8, 12.2 - .25 * x), hinge=(.1, .1)) for x in (7.6, 13.8)],
    )
