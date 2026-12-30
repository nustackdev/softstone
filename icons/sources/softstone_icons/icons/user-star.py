"""The person of `user-cog`, one shoulder comes down round a star. It is solid like that gear: no room for its white."""
from softstone_icons.parts import *

LUCIDE = 'user-star'
CATEGORY = 'people'
TAGS = 'favourite person, vip, best, featured'
STATUS = 'approved'


def bust():
    """a body beside a tool: one shoulder comes down round the tool"""
    return [body([(1, 13.4, (7.6, 5.4)), (10.9, 13.4, (3.8, 4.4)), (10.9, 22.8, 1.5), (1, 22.8, 1.5)]),
            opening(box(3, 20.1, 16, 25, 0)), opening(box(6, 17.6, 16, 25, 0))]


def ray(k, far):
    """a point far from the middle; the first one stands upright, ten go around"""
    a = math.radians(36 * k - 90)
    return 17.4 + far * math.cos(a), 17.6 + far * math.sin(a)


def draw():
    star = dot(17.4, 17.4, ink=True)
    star.points = [(*ray(k, 3 if k % 2 else 6.1), .75) for k in range(10)]
    for k in range(8, -1, -2):
        star.points = blunt(star.points, k, 1, .45)
    return Icon(head(7.6, 6.4, 4.6, 5.1), bust(), star)
