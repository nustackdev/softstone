"""A key that points down: a large bow with its hole, and a shaft with two steps for teeth."""
from softstone_icons.parts import *

LUCIDE = 'key-round'
CATEGORY = 'code'
TAGS = 'password, access, secret, login'
STATUS = 'approved'


def draw():
    return Icon(
        body([
            (8.6, 1.2, 7), (22.8, 1.2, 7.1), (22.8, 15.4, 7.1), (11, 15.4, 1.2), (11, 18.8, 1.4), (7.6, 18.8, 1.2),
            (7.6, 22.6, 1.6), (1.4, 22.6, 2), (1.4, 17.2, 1.8), (8.6, 10, 1.4),
        ]),
        dot(16.6, 7.4, 1.7),
    )
