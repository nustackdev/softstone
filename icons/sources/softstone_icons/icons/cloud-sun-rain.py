"""The sun of cloud-sun with five rays, the cloud and two drops of cloud-moon-rain."""
from softstone_icons.parts import *

LUCIDE = 'cloud-sun-rain'
CATEGORY = 'things'
TAGS = 'sun shower, weather, april, forecast'
STATUS = 'approved'
CURVE = 'lobes are round, one bend of ours has to become eight for them'


def draw():
    k, x, y = 0.58, 0.42, 5.88        # the cloud at this size, from here
    lobes = [arc(x + 9.1 * k, y + 12.1 * k, 8.1 * k, 90, 330), (x + 16.9 * k, y + 9.4 * k, (.8, .4)),
             arc(x + 17.6 * k, y + 14.8 * k, 5.4 * k, 270, 450)]
    return Icon(
        body(round_form(15.8, 8, 3.1)),
        body(lobes),
        [line(*turn([(15.8, 1), (15.8, 3.3)], 90 * k, 15.8, 8)) for k in (0, 1)],
        [line(*turn([(15.8, .4), (15.8, 3)], 45 * k, 15.8, 8)) for k in (-1, 1, 3)],
        line((5, 19.6), (5, 23)), line((9.8, 19.6), (9.8, 23)),
    )
