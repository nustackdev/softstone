"""The outline of brain and a small gear in its middle. It is a ring with teeth, so the hub is dark when filled."""
from softstone_icons.parts import *

LUCIDE = 'brain-cog'
CATEGORY = 'code'
TAGS = 'ai, machine learning, reasoning, thinking, model'
STATUS = 'approved'


def draw():
    half = [
        (12, 21, .8), (9.8, 23.1, 2.1), (4.7, 22, 2.5), (4.3, 18.7, .8), (1.3, 17.2, 2.4), (1, 12.9, 1.8),
        (3.3, 11.6, .8), (1.4, 9.9, 1.7), (2.1, 5.9, 2), (5.1, 4.9, .8), (6, 1.7, 2), (9.9, .9, 2), (12, 3, .8),
    ]
    white = [
        (12, 18.6, .7), (9.4, 21, 1), (6.6, 20.7, 1.7), (6.2, 17.4, 1.6), (3.4, 15.9, .95), (3.1, 14, .9),
        (5.2, 12, 1.4), (3.6, 9.2, .9), (3.9, 7.3, .9), (6.9, 6.4, 1.6), (7.6, 3.3, 1.3), (9.5, 3, .6), (12, 5.4, .7),
    ]
    return Icon(
        body(mirror(half), white=mirror(white)), line(*round_form(12, 12, 2.4), closed=True),
        line((12, 2.4), (12, 6.3), heavy=2.4), line((12, 17.7), (12, 21.6), heavy=2.4),
        [line(*turn([(12, 9), (12, 7)], 60 * k + 30)) for k in range(6)],
    )
