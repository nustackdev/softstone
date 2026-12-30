"""A bird from the side: one line from the head to the tail, a full belly, a wing on the back, two legs."""
from softstone_icons.parts import *

LUCIDE = 'bird'
CATEGORY = 'life'
TAGS = 'animal, tweet, nature, fly, wings'
STATUS = 'approved'
ALLOWED = {'thick': 'the beak is solid, too small for a white inside'}


def draw():
    back, belly = [(.4, 19.6, 2), (12, 1.6, (4.8, 4)), (20, 1.6, (3.6, 3.8))], (20, 19.6, (9, 9.6))
    return Icon(
        body(blunt([*back, (20, 5.4, .4), (22.9, 6.6, .75), (22.9, 8.1, .75), (20, 9.3, .4), belly], 0, 1.3, 1),
             white=grow([*back, belly], -LINE)),
        line((9.4, 19), (9.4, 22.8), ink=True), line((14, 19), (14, 22.8), ink=True),
        dot(15, 6.6),
        line((7.6, 9.8), (14, 12, (5, 5)), (11.6, 18.6), hinge=(1.6, 1.6)),
    )
