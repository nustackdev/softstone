"""A crown of five round lobes, flat below, on a trunk that runs up into it."""
from softstone_icons.parts import *

LUCIDE = 'tree-deciduous'
CATEGORY = 'things'
TAGS = 'forest, nature, oak, park, leaf'
STATUS = 'approved'
CURVE = 'lobes are round, with our curve they are boxes'


def draw():
    right = [arc(12, 6, 4.9, -90, -22), (16.85, 5.33, 1), arc(17.3, 9.2, 3.9, -83, 11),
             (20.84, 10.83, .9), arc(18.2, 14.6, 4.6, -41, 90)]
    left = [arc(5.8, 14.6, 4.6, 90, 221), (3.16, 10.83, .9),
            arc(6.7, 9.2, 3.9, 169, 263), (7.15, 5.33, 1), arc(12, 6, 4.9, 202, 270)]
    return Icon(body(right + left), line((12, 18.4), (12, 22.8), ink=True),
                line((12, 18.4), (12, 11.6), ink=False, filled=((12, 16.2), (12, 11.6))))
