"""What an icon is made of. From one list of parts come both states, outlined and filled.

The names of the parts are lower case because they read as words: Icon(body(...), line(...), dot(...))."""
import pathops

from nuglyph.pen import (
    LINE,
    OVER,
    SIGN,
    add,
    both,
    cut,
    grow,
    outline,
    pair,
    round_form,
    soften,
    stroke,
    true_circle,
    unit,
)


class Part:
    """points, and what a part may be told besides them"""
    kind = ''

    def __init__(self, points, **more):
        self.points, self.over, self.more = points, False, more


class body(Part):
    """a closed form. Outlined: its line runs inside the edge. Filled: solid. `white` replaces the inside by hand"""
    kind = 'body'

    def solid(self):
        return outline(self.points)

    def ring(self):
        inside = self.more.get('white') or grow(self.points, -LINE)
        return cut(self.solid(), outline(inside))


class disc(body):
    """a true circle, for the icons `circle` and `circle-dashed` and nothing else: what is round is `round_form`. The
    check refuses it unless the file of the icon says ALLOWED = {'circle': the reason}. So it is not in parts.py.
    hollow=True: it stays a ring when filled, 2.8 thick and heavier to the inside, like the lines of a sign"""

    def __init__(self, x, y, r, hollow=False):
        super().__init__(round_form(x, y, r))
        self.circle, self.hollow = (x, y, r), hollow

    def solid(self):
        return self.ring(SIGN) if self.hollow else true_circle(*self.circle)

    def ring(self, w=LINE):
        x, y, r = self.circle
        return cut(true_circle(x, y, r), true_circle(x, y, r - w))


class line(Part):
    """a line along its middle. Inside a body it turns white in the filled set, outside it stays ink. hinge=(0, 2): the
    white stops 2 before the edge at its last end, so the piece behind it does not float loose. Only when filled:
    filled=(p, p) puts it elsewhere, so that equal parts stay equal, and heavy=2.8 draws it that thick"""
    kind = 'line'

    def __init__(self, *points, closed=False, **more):
        super().__init__(list(points), **more)
        self.closed = closed

    def when_filled(self):
        """the line as the filled set has it"""
        if 'filled' not in self.more:
            return self
        moved = line(*self.more['filled'], closed=self.closed, **self.more)
        moved.over = self.over
        return moved

    def form(self, w, longer=(0, 0), end=None):
        if self.closed:
            # a heavier ring grows to the inside, so the outer edge stays where it is
            return cut(outline(grow(self.points, LINE / 2)), outline(grow(self.points, LINE / 2 - w)))
        return stroke(self.points, w, longer, end)


class hole(Part):
    """a closed form inside a body. Outlined: a ring. Filled: white, whole"""
    kind = 'hole'


class dot(Part):
    """a round dot, a little thicker than the line"""
    kind = 'dot'

    def __init__(self, x, y, r=1.35, tall=None, **more):
        super().__init__(round_form(x, y, r, tall), **more)


class seam(line):
    """a white line of the filled set only, where a plain solid needs its second part shown. Runs 2 past its ends, so it
    parts the body; longer=0 keeps it where it is"""
    kind = 'seam'


class clear(Part):
    """takes a form out of everything before it, in both sets"""
    kind = 'clear'


class opening(Part):
    """takes a form out of the outlined set only: a door open to the ground, a box open at the top"""
    kind = 'opening'


def over(*parts, gap=OVER):
    """these parts lie on top: everything before them keeps `gap` away"""
    for p in parts:
        p.over = gap
    return list(parts)


def _flat(parts):
    for p in parts:
        yield from _flat(p) if isinstance(p, (list, tuple)) else [p]


class Icon:
    """sign=True: nothing in it can fill, so the filled set draws the same lines heavier"""

    def __init__(self, *parts, sign=False):
        self.parts, self.sign = list(_flat(parts)), sign

    def _bodies_before(self, i):
        solid = pathops.Path()
        for p in self.parts[:i]:
            if p.over:
                solid = cut(solid, self._wide(p))
            if p.kind == 'body':
                solid = add(solid, p.solid())
            elif p.kind == 'clear':
                solid = cut(solid, outline(p.points))
        return solid

    @staticmethod
    def _wide(p):
        if p.kind == 'line':
            return p.form(LINE + 2 * p.over, (p.over, p.over), 1.4)
        return outline(grow(p.points, p.over))

    def inside(self, i):
        """is part i inside a body that comes before it"""
        p = self.parts[i]
        if 'ink' in p.more:
            return not p.more['ink']
        if p.over:
            return False
        solid = self._bodies_before(i)
        shape = p.form(LINE) if p.kind == 'line' else outline(p.points)
        return abs(both(shape, solid).area) > abs(shape.area) * .6

    def draw(self, filled):
        """the state as one path"""
        ink = pathops.Path()
        w = SIGN if filled and self.sign else LINE
        for i, p in enumerate(self.parts):
            if filled and p.kind == 'line':
                p = p.when_filled()
            if p.over:
                ink = cut(ink, self._wide(p))
            if p.kind == 'body':
                ink = add(ink, p.solid() if filled else p.ring())
            elif p.kind == 'clear':
                ink = cut(ink, outline(p.points))
            elif p.kind == 'opening':
                ink = ink if filled else cut(ink, outline(p.points))
            elif p.kind == 'seam':
                if filled:
                    ink = cut(ink, p.form(LINE, pair(p.more.get('longer', 2))))
            elif p.kind == 'hole':
                form = outline(p.points)
                ink = cut(ink, form) if filled else add(ink, cut(form, outline(grow(p.points, -LINE))))
            elif p.kind == 'dot':
                form = outline(p.points)
                ink = cut(ink, form) if filled and self.inside(i) else add(ink, form)
            elif p.kind == 'line':
                if self.inside(i):
                    solid = self._bodies_before(i)
                    longer = [2 if not p.closed and self._at_edge(q, solid) else 0 for q in (p.points[0], p.points[-1])]
                    thick = p.more.get('heavy', LINE) if filled else LINE
                    form = p.form(thick, longer)
                    if filled and 'hinge' in p.more:
                        h, q = pair(p.more['hinge']), list(p.points)
                        for i, j, k in ((0, 1, 0), (-1, -2, 1)):
                            if h[k]:
                                u = unit(q[i], q[j])
                                q[i], longer[k] = (q[i][0] + u[0] * h[k], q[i][1] + u[1] * h[k]), 0
                        form = stroke(q, thick, longer)
                    ink = cut(ink, form) if filled else add(ink, both(form, solid))
                else:
                    ink = add(ink, p.form(p.more.get('heavy', w) if filled else w))
        return soften(ink)

    @staticmethod
    def _at_edge(q, solid):
        """does an end sit on the line of the body, so that it joins it"""
        near = outline(round_form(q[0], q[1], .9))
        return abs(both(near, solid).area) < abs(near.area) * .999 or not Icon._deep(q, solid)

    @staticmethod
    def _deep(q, solid):
        near = outline(round_form(q[0], q[1], 1.3))
        return abs(both(near, solid).area) > abs(near.area) * .999
