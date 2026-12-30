"""A tilted bucket with the level of its paint, a handle and one drop. Filled, the paint stands at its level."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'paint-bucket'
CATEGORY = 'things'
TAGS = 'fill, colour, background, pour'
STATUS = 'approved'


class Space(seam):
    """a form that is white in the filled set only"""

    def form(self, w, longer=(0, 0), end=None):
        return outline(self.points)



def draw():
    drop = dot(12, 12)      # solid in both states: too small for a white inside
    drop.points = mirror([(18, 22.9, (1.9, 1.8)), (16.5, 19.8, (1.7, 2.8)), (19.9, 14.8, 1.2)], 19.9)
    return Icon(
        body([(10.9, .4, 2), (20.6, 10.1, 2), (9.9, 20.8, 5), (.2, 11.1, 5)]),
        Space((10.9, 3.2, 1.2), (17.7, 10, .7), (4.1, 10, .7), longer=0),
        line((2, 11), (19, 11), ink=True),
        line((5.4, 1.6), (10.6, 6.8), ink=True),
        drop,
    )
