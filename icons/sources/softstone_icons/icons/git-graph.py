"""Two lines of commits. A third one bends down into the middle line."""
from softstone_icons.parts import *

LUCIDE = 'git-graph'
CATEGORY = 'code'
TAGS = 'history, branches, network, log, source control'
STATUS = 'approved'


def draw():
    return Icon(
        line((4.8, 7.6), (4.8, 16.4)),
        line((12, 1.5), (12, 22.5)),
        line((19.2, 7.6), (19.2, 15.8, 4.6), (12, 15.8)),
        body(round_form(4.8, 4.8, 3.8)),
        body(round_form(4.8, 19.2, 3.8)),
        body(round_form(19.2, 4.8, 3.8)),
    )
