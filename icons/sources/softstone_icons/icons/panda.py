"""A wide head with two dark round ears, slanted eye patches and a nose."""
from softstone_icons.parts import *

LUCIDE = 'panda'
CATEGORY = 'life'
TAGS = 'bear, animal, china, zoo'
STATUS = 'approved'


def draw():
    patches = [dot(8, 13.2, 1.7, 2.5), dot(16, 13.2, 1.7, 2.5)]
    for p, x, lean in zip(patches, (8, 16), (35, -35)):
        p.points = turn(p.points, lean, x, 13.2)
    face = round_form(12, 13.4, 9.8, 9.2)
    return Icon(
        dot(4.8, 5, 3.8), dot(19.2, 5, 3.8),
        clear(face), body(face), patches, dot(12, 17.8, 1.6, 1.2),
    )
