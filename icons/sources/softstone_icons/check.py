"""Does an icon keep the laws that can be measured?

    uv run python -m softstone_icons.check                   every icon
    uv run python -m softstone_icons.check bell mail         only these
    uv run python -m softstone_icons.check variants          every variation in variants/, or variants/key-2 for one
    uv run python -m softstone_icons.check --report [names]  numbers for the eye, no verdict: ink against the category,
                                                     middle of the ink, long edges between two pixels at 16

RULES says what is held. An icon that breaks one on purpose says so in its own file: ALLOWED = {'thick': 'the reason'}.
True arcs are free, but the file says why ours does not fit: CURVE = 'the arrow turns, a squircle stops it'.
The check cannot see whether an icon is beautiful, understood or fits its family."""
import argparse
import math
import re
import sys
from concurrent.futures import ProcessPoolExecutor

from shapely import STRtree
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import nearest_points, unary_union

from softstone_icons import pen
from softstone_icons.library import CATEGORIES, STATES, STATUS, load, names, variants
from softstone_icons.pen import HANDLE, LINE, SIGN, contours, path_data, raw

WHITE = 1.5  # the least white: one pixel at 16
BOX = .95, 23.05  # 1 stays free on every side; .05 is for rounding
# The icons that may have a circle made of many short bends. The list is closed: an ALLOWED does not open it
IMITATIONS = {'cog': 'its wheel is many short bends. Approved that way before true arcs were there, and locked'}
RULES = {
    'draws': 'the file can be drawn, in both states',
    'about': 'lucide name, category, tags and status are there',
    'box': 'nothing is closer than 1 to the edge of the box',
    'thin': 'no line is thinner than 2, or 2.8 in a filled sign. A line that says heavy is held to that, never under 2',
    'thick': 'no outlined line is thicker than 2',
    'white': 'no white is thinner than 1.5',
    'outline': 'no outline crosses itself',
    'curve': 'every bend is our curve or a true arc, or a piece of one',
    'reason': 'an icon with true arcs says why in one line: CURVE',
    'imitation': 'no circle made of many short bends',
    'corner': 'no corner is raw',
    'crumb': 'no piece is too small to see',
    'svg': 'one path of M, L, C and Z',
    'silhouette': 'both states share one outer shape',
}


def at(s, t):
    """the place at share t of a bend"""
    u = 1 - t
    return tuple(u**3 * a + 3 * u * u * t * b + 3 * u * t * t * c + t**3 * e for a, b, c, e in zip(*s))


def points(contour, n=10):
    """a contour as points close enough to measure on"""
    out = []
    for s in contour:
        if len(s) == 2:
            out.append(s[0])
            continue
        for i in range(n):
            out.append(at(s, i / n))
    return out


def shape(path, bad):
    """the ink as one shape; whites are the contours that run the other way"""
    polys = [Polygon(points(c)) for c in contours(path)]
    for p in polys:
        if not p.is_valid:
            bad.append(('outline', 'crosses itself near (%.1f, %.1f)' % (p.centroid.x, p.centroid.y)))
    polys = [p.buffer(0) for p in polys]
    ink = Polygon()
    for p in sorted(polys, key=lambda p: -p.area):
        ink = ink.symmetric_difference(p)
    return ink


def pieces(g):
    return [p for p in getattr(g, 'geoms', [g]) if not p.is_empty and p.area > 0]


def where(p):
    q = p.representative_point()
    return f'at ({q.x:.1f}, {q.y:.1f})'


def ours(s):
    """is this cubic a whole bend of ours: both handles .7832 of the way to where its tangents meet"""
    (ax, ay), (bx, by), (cx, cy), (dx, dy) = s
    ux, uy, vx, vy = bx - ax, by - ay, cx - dx, cy - dy
    w = ux * vy - uy * vx
    if abs(w) < 1e-9:
        return False
    t = ((dx - ax) * vy - (dy - ay) * vx) / w
    k = ((dx - ax) * uy - (dy - ay) * ux) / w
    return abs(1 / t - HANDLE) < .02 and abs(1 / k - HANDLE) < .02 if t and k else False


def says_why(text):
    """is it a reason: one line, and more than a word"""
    return isinstance(text, str) and len(text.split()) > 1 and len(text.strip().splitlines()) == 1


def too_thin(ink, width):
    """what a round brush a little smaller than the line cannot reach. Corners leave a rest too, so its size counts"""
    brush = width * .42
    return ink.difference(ink.buffer(-brush).buffer(brush * 1.02))


def heavy_lines(icon):
    """{thickness: where the filled lines lie that say `heavy`}: they are held to their own thickness, never under 2"""
    out, drawn = {}, len(pen.DRAWN)
    for i, p in enumerate(icon.parts):
        if p.kind == 'line' and 'heavy' in p.more and not icon.inside(i):  # inside a body it is white, not ink
            wide = p.more['heavy']
            lies = shape(p.when_filled().form(wide), []).buffer(.05)
            out.setdefault(max(wide, LINE), []).append(lies)
    del pen.DRAWN[drawn:]       # these bends are not part of the icon
    return {wide: unary_union(some) for wide, some in out.items()}


def imitations(bends):
    """runs of short bends in the order the pen drew them that together turn like a circle. A form of ours turns 45
    degrees or more with a bend: cloud does, and stays free"""
    out, run, last = [], [], None
    for bend in [*bends, None]:
        turned = 0
        if bend and math.dist(bend[0], bend[1]) > 1e-6 and math.dist(bend[2], bend[3]) > 1e-6:
            a, b = (math.atan2(q[1] - p[1], q[0] - p[0]) for p, q in (bend[:2], bend[2:]))
            turned = math.degrees((b - a + math.pi) % (2 * math.pi) - math.pi)
        short = 1 < abs(turned) < 40
        long = max(math.dist(bend[0], bend[3]), .1) if bend else 0
        goes_on = run and short and turned * run[-1] > 0 and math.dist(last, bend[0]) < long * .3
        if not goes_on:
            if len(run) > 2 and abs(sum(run)) >= 90:
                out.append(('imitation', f'{len(run)} short bends make an arc near ({last[0]:.1f}, {last[1]:.1f})'))
            run = []
        if short:
            run.append(turned)
            last = bend[3]
    return out


def foreign(path):
    """bends that are neither ours nor a true arc of the pen, nor a piece of one"""
    own = [b for b in pen.DRAWN if ours(b)] + pen.CIRCLES
    lines = [LineString([at(b, i / 40) for i in range(41)]) for b in own]
    tree = STRtree(lines) if lines else None
    out = [('curve', 'the pen drew a bend that is not ours')] if any(
        math.dist(b[0], b[3]) > .3 for b in pen.DRAWN if not ours(b)) else []
    for c in contours(path):
        for s in c:
            if len(s) == 2 or math.dist(s[0], s[3]) < .3 or ours(s):
                continue
            some = [Point(at(s, t)) for t in (.1, .3, .5, .7, .9)]
            near = tree.query(some[2].buffer(.1)) if tree else []
            if not any(max(lines[i].distance(p) for p in some) < .03 for i in near):
                out.append(('curve', f'a bend at ({s[0][0]:.1f}, {s[0][1]:.1f}) is neither our curve nor a true arc'))
    return out


def state_faults(entry, state):
    """(the ink of a state, what is wrong with it as (rule, text))"""
    bad = []
    filled = state == 'filled'
    pen.DRAWN.clear()
    pen.CIRCLES.clear()
    path = entry.icon.draw(filled)
    drawn = list(pen.DRAWN)
    if not contours(path):
        return None, [('draws', 'nothing is drawn')]
    ink = shape(path, bad)
    x0, y0, x1, y1 = ink.bounds
    if min(x0, y0) < BOX[0] or max(x1, y1) > BOX[1]:
        bad.append(('box', f'reaches from {x0:.2f}, {y0:.2f} to {x1:.2f}, {y1:.2f}'))
    width = SIGN if filled and entry.icon.sign else LINE
    own = heavy_lines(entry.icon) if filled else {}
    for place, wide in [(ink.difference(unary_union(list(own.values()))), width)] + [(at, w) for w, at in own.items()]:
        for p in pieces(too_thin(ink, wide).intersection(place)):
            if p.area > .7:
                bad.append(('thin', f'{where(p)}, rest {p.area:.2f}'))
    if not filled:
        dots = [Polygon(points(contours(pen.outline(p.points))[0])) for p in entry.icon.parts if p.kind == 'dot']
        for p in pieces(ink.buffer(-LINE * .62).difference(unary_union(dots))):  # a joint may swell a little
            if p.area > 1.25:
                bad.append(('thick', f'{where(p)}, rest {p.area:.2f}'))
    brush = WHITE / 2 - .02
    for p in pieces(ink.buffer(brush).buffer(-brush * 1.02).difference(ink)):
        if p.area > .75:
            bad.append(('white', f'under {WHITE} {where(p)}, rest {p.area:.2f}'))
    # The brush overlooks a tip that comes near an edge: the narrow place is short. So pieces are measured too
    apart = pieces(ink)
    for i, one in enumerate(apart):
        for other in apart[:i]:
            if one.distance(other) < WHITE - .05:
                spot = nearest_points(one, other)[0]
                bad.append(('white', f'two pieces {one.distance(other):.2f} apart at ({spot.x:.1f}, {spot.y:.1f})'))
    for contour in contours(path):
        for i, turned in raw(contour, 32):
            x, y = contour[i][0]
            bad.append(('corner', f'at ({x:.1f}, {y:.1f}), {math.degrees(turned):.0f} degrees'))
    bad += foreign(path)
    own_name = entry.name.removeprefix('variants/')
    own_name = re.sub(r'-\d$', '', own_name) if own_name != entry.name else own_name
    if pen.CIRCLES and not says_why(entry.curve):
        bad.append(('reason', 'it has a true arc. Say in one line why our curve does not fit: CURVE = ...'))
    if own_name not in IMITATIONS:
        bad += dict.fromkeys(imitations(drawn))     # the same wheel is drawn more than once
    if not re.fullmatch(r'[MLCZ0-9 .\-]+', path_data(path)):
        bad.append(('svg', 'the path has something other than M, L, C and Z'))
    bad += [('crumb', f'{where(p)}, area {p.area:.1f}') for p in pieces(ink) if p.area < 4]
    return ink, bad


def filled_up(ink):
    """the outer shape: narrow gaps closed, holes gone"""
    return unary_union([Polygon(p.exterior) for p in pieces(ink.buffer(3).buffer(-3).union(ink))])


def silhouette_faults(outlined, filled, sign):
    bad = []
    grown = (SIGN - LINE) / 2 if sign else 0
    if max(abs(p - q) for p, q in zip(outlined.bounds, filled.bounds)) > grown + .2:
        sizes = ' and '.join(str(tuple(round(v, 1) for v in ink.bounds)) for ink in (outlined, filled))
        bad.append(('silhouette', f'the states differ in size: {sizes}'))
    rest = outlined.difference(filled_up(filled).buffer(.35 + grown)).area
    if not sign:
        rest += filled.difference(outlined.convex_hull.buffer(.35)).area
    if rest > 2:  # white lines that run out at the edge leave a little
        bad.append(('silhouette', f'{rest:.1f} of one state lies outside the other'))
    return bad


def about_faults(entry):
    """a variation needs no words, its icon has them"""
    if entry.name.startswith('variants/'):
        return []
    bad = []
    if not entry.lucide:
        bad.append(('about', 'LUCIDE is missing: the lucide icon it stands for'))
    if entry.category not in CATEGORIES:
        bad.append(('about', f'CATEGORY is {entry.category!r}, not one of {", ".join(CATEGORIES)}'))
    if len(entry.tags) < 2 or len(set(entry.tags)) < len(entry.tags):
        bad.append(('about', 'TAGS needs two words or more, none of them twice'))
    if entry.status not in STATUS:
        bad.append(('about', f'STATUS is {entry.status!r}, not one of {", ".join(STATUS)}'))
    if not all(rule in RULES and why for rule, why in entry.allowed.items()):
        bad.append(('about', 'ALLOWED names a rule that does not exist, or no reason'))
    return bad


def faults(name):
    """everything that is wrong with an icon, as (state, rule, text)"""
    try:
        entry = load(name)
        bad = [('both', *b) for b in about_faults(entry)]
        inks = []
        for state in STATES:
            ink, found = state_faults(entry, state)
            inks.append(ink)
            bad += [(state, *b) for b in found]
        if all(inks):
            bad += [('both', *b) for b in silhouette_faults(*inks, entry.icon.sign)]
    except Exception as error:  # whatever an icon file may do wrong
        return [('both', 'draws', f'{type(error).__name__}: {error}')]
    # two rules no ALLOWED can excuse: one has a line of its own, the other a list here
    return [b for b in bad if b[1] not in entry.allowed or b[1] in ('reason', 'imitation')]


def check(some):
    """{name: faults}, looked at at the same time"""
    if len(some) < 12:
        return {n: faults(n) for n in some}
    with ProcessPoolExecutor() as pool:
        return dict(zip(some, pool.map(faults, some, chunksize=4)))


def measure(name):
    """(ink outlined, ink filled, middle of the filled ink, long edges off the 16 px grid)"""
    icon = load(name).icon
    paths = [icon.draw(state == 'filled') for state in STATES]
    outlined, filled = (shape(p, []) for p in paths)
    off = set()
    for contour in contours(paths[0]):
        for s in contour:
            for i in (0, 1):
                if len(s) == 2 and math.dist(*s) >= 6 and abs(s[0][i] - s[1][i]) < .01:
                    # one side of the line on a whole pixel is enough
                    if all(abs(((s[0][i] + shift) / 1.5 + .5) % 1 - .5) > .05 for shift in (-LINE, 0, LINE)):
                        off.add(round(s[0][i], 2))
    return outlined.area, filled.area, filled.centroid.x - 12, filled.centroid.y - 12, sorted(off)


def report(some):
    every = names()
    with ProcessPoolExecutor() as pool:
        numbers = dict(zip(every, pool.map(measure, every, chunksize=4)))
    print('ink      area, and its distance from the middle of the category (of all, if the category has fewer than 4)\n'
          'middle   how far the middle of the ink lies from the middle of the box\n'
          'edges    long straight ones that fall between two pixels at 16\n')
    for name in some or every:
        own = [n for n in every if load(n).category == load(name).category]
        own = own if len(own) > 3 else every
        row = ''
        for k, state in enumerate(STATES):
            middle = sorted(numbers[n][k] for n in own)[len(own) // 2]
            row += f'{state} {numbers[name][k]:4.0f} {numbers[name][k] / middle * 100 - 100:+4.0f}%   '
        *_, x, y, edges = numbers[name]
        print(f'{name:20} {row}middle {x:+.1f} {y:+.1f}   edges {" ".join(map(str, edges)) or "fine"}')


def main():
    options = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    options.add_argument('names', nargs='*')
    options.add_argument('--report', action='store_true')
    given = options.parse_args()
    if given.report:
        return report(given.names)
    some = variants() if given.names == ['variants'] else given.names or names()
    found = check(some)
    for name, bad in found.items():
        for state, rule, text in bad:
            print(f'{name:22} {state:9} {rule:11} {text}')
    failed = sum(map(bool, found.values()))
    print(f'{len(some) - failed} of {len(some)} icons pass')
    sys.exit(bool(failed))


if __name__ == '__main__':
    main()
