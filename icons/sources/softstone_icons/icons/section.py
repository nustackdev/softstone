"""Two S of softstone display that share a middle. The lower half is the upper one, turned."""
from softstone_icons.parts import *

LUCIDE = 'section'
CATEGORY = 'writing'
TAGS = 'paragraph, law, clause, legal'
STATUS = 'approved'


def draw():
    half = [(16.4, 2.4), (7.4, 2.4, 2.7), (7.4, 7.5, 2.4), (16.6, 9.5, 2.4), (16.6, 16.5, 2.4), (12, 15.5)]
    return Icon(line(*half), line(*turn(half, 180)), sign=True)
