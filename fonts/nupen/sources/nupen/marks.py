"""Arrows, marks, shapes and keys for interfaces: the arrow of signs.py turned, and shapes made of the one bend."""
import math

from .measures import CAP_HEIGHT
from .pen import COUNTER_HANDLE, HANDLE, Outline, glyph
from .pieces import box, stroke
from .signs import MATHS_MIDDLE, arrow, arrow_bar, arrow_head, cross, level_bar, oval, placed

MARK_MIDDLE = 47.5  # the middle of marks and shapes: half way up a capital, a hair lower


def quiet_stroke(w, bold):
    """An open sign with several strokes gets full, or empty, faster than a letter, so its strokes change less."""
    return w.at(1, regular=1.06, black=.92) * w.by_stem(bold)


# ---------- arrows: → turned
@glyph('←')
def arrowleft(w):
    return placed(arrow(w).rotate(180), MATHS_MIDDLE)


def upright_arrow(w, degrees):
    """upright strokes look thinner and longer than level ones, so the bar is thicker and the arrow shorter"""
    return placed(arrow(w, 79, 16).rotate(degrees), MATHS_MIDDLE + 1)


@glyph('↑')
def arrowup(w):
    return upright_arrow(w, 90)


@glyph('↓')
def arrowdown(w):
    return upright_arrow(w, -90)


def diagonal_arrow(w, degrees, upper, lower):
    """One arm of the head lies level and is thinner, the other one stands. In a heavy weight the arms are longer, or
    the head is a block."""
    half_height = w.at(28.5, regular=28.5, black=31)
    return placed(arrow(w, 87, 15.4, upper, lower, half_height).rotate(degrees), MATHS_MIDDLE)


@glyph('↗')
def arrowupright(w):
    return diagonal_arrow(w, 45, 14.6, 15.8)


@glyph('↘')
def arrowdownright(w):
    return diagonal_arrow(w, -45, 15.8, 14.6)


@glyph('↙')
def arrowdownleft(w):
    return diagonal_arrow(w, -135, 14.6, 15.8)


@glyph('↖')
def arrowupleft(w):
    return diagonal_arrow(w, 135, 15.8, 14.6)


@glyph('↔')
def arrowboth(w):
    width = 108
    head, places = arrow_head(w, width, MATHS_MIDDLE, half_height=27)
    outline = Outline(level_bar(width - 16, MATHS_MIDDLE, arrow_bar(w), left=8), head, Outline(head).mirror(width))
    return outline.weld(w.at(2.4, regular=2, black=2.8), *places, *((width - x, y) for x, y in places)), width


@glyph('↵')
def enter(w):
    """comes down as a stem, turns with the bend of u, leaves as the arrow. Drawn looking right, then mirrored"""
    width, stem, middle = 86, quiet_stroke(w, 16.6), 33
    head, places = arrow_head(w, width, middle, half_height=26)
    line = [(stem / 2, 90, 0), (stem / 2, middle, (34, 37)), (width - 9, middle, 0)]
    outline = Outline(head, stroke(line, [stem, arrow_bar(w)], (w.by_stem(7.4),) * 2, (6, 6)))
    return outline.weld(w.at(2.4, regular=2, black=2.8), *places).mirror(width), width


# ---------- yes and no
@glyph('✓')
def check(w):
    line = [(0, 41, 0), (26, 13, -2), (74, 75, 0)]
    end = (w.by_stem(7.4),) * 2
    return placed(Outline(stroke(line, [w.by_stem(17.46), w.by_stem(18)], end, end)), MARK_MIDDLE)


@glyph('✕')
def cancel(w):
    """bigger and heavier than the multiply sign: it has the weight of the letters"""
    stem = w.by_stem(17.6)
    return placed(cross(93, stem, stem, 0, w.by_inner_corner(3), w.by_stem(7.2)).rotate(45), MARK_MIDDLE)


# ---------- shapes
def rounded_square(size, bend, inset=0):
    """a square on the middle of the marks, this much smaller on every side. With a bend of half its size it is round"""
    bottom, top = MARK_MIDDLE - size / 2, MARK_MIDDLE + size / 2
    return oval(inset, bottom + inset, size - inset, top - inset, (bend, bend))


@glyph('●')
def black_circle(w):
    return Outline(rounded_square(71, 35.5)), 71


@glyph('○')
def white_circle(w):
    """clearly larger than o, so it never reads as a letter"""
    stem = quiet_stroke(w, 14.6)
    return Outline(rounded_square(77, 38.5)).cut(rounded_square(77, 38.5 - stem, stem), handle=HANDLE), 77


@glyph('■')
def black_square(w):
    return Outline(rounded_square(64, 7.4)), 64


@glyph('□')
def white_square(w):
    stem = quiet_stroke(w, 14.4)
    counter = rounded_square(68, w.by_inner_corner(4.6), stem)
    return Outline(rounded_square(68, 8)).cut(counter, handle=COUNTER_HANDLE), 68


def triangle(degrees, middle):
    """points to the right, then turned. The tips have an even, soft bend, so the sides flow into them without a nose"""
    width, height, tip = 74.5, 86, (14.5, 14.5, .53)
    points = [(-width / 2, -height / 2, tip), (-width / 2, height / 2, tip), (width / 2, 0, tip)]
    return placed(Outline(points).rotate(degrees), middle)


@glyph('▲')
def triangle_up(w):
    return triangle(90, MARK_MIDDLE + 3)


@glyph('▼')
def triangle_down(w):
    return triangle(-90, MARK_MIDDLE - 2)


@glyph('▶')
def triangle_right(w):
    return triangle(0, MARK_MIDDLE)


@glyph('◀')
def triangle_left(w):
    return triangle(180, MARK_MIDDLE)


@glyph('★')
def star(w):
    """ten points around the middle, by turns a soft tip and a tight inner corner"""
    points = []
    for i in range(10):
        radius, corner = (51.5, (9.5, 9.5, .54)) if i % 2 == 0 else (51.5 * .52, 3.2)
        angle = math.pi * (.5 - i / 5)
        points.append((radius * math.cos(angle), radius * math.sin(angle), corner))
    return placed(Outline(points), MARK_MIDDLE + 1.5)


# ---------- keys
@glyph('⌘')
def command(w):
    """four round loops on the corners of a small square"""
    # The loops hold the smallest whites of all marks, so in Black the white grows and the stroke hardly does.
    thickness = w.at(13.4, regular=9.6, black=14.7)
    white = w.at(15.6, regular=19, black=16.6)  # inside a loop
    near = 2 * thickness + white  # the size of a loop, and the near side of the square in the middle
    far = near + 1.2 + white  # a square looks smaller than its side, a loop larger
    size = near + far
    outside, inside = .48 * near, white / 2
    loop = [(0, 0, (outside, outside)), (0, near, (outside, outside)), (near, near, 0), (near, 0, (outside, outside))]
    start, end = thickness, thickness + white
    hole = [(start, start, (inside, inside)), (start, end, (inside, inside)), (end, end, w.by_inner_corner(2.2)),
            (end, start, (inside, inside))]

    def moved(points, right, top):
        """the points of the lower left loop in another corner, still clockwise"""
        points = [(size - x if right else x, size - y if top else y, corner) for x, y, corner in points]
        return points if right == top else points[::-1]

    outline = Outline(box(near - 1, near - thickness, far + 1, far + thickness, 0),
                      box(near - thickness, near - 1, far + thickness, far + 1, 0))
    for right in (False, True):
        for top in (False, True):
            outline.add(moved(loop, right, top)).cut(moved(hole, right, top), handle=HANDLE)
    outline.cut(box(near, near, far, far, w.by_inner_corner(2.2)))
    outer_sides = near - thickness, far + thickness
    outline.weld(w.by_inner_corner(2), *((x, y) for x in (near, far) for y in outer_sides),
                 *((x, y) for x in outer_sides for y in (near, far)))
    return outline.shift(0, (CAP_HEIGHT - size) / 2), size


@glyph('⌥')
def option(w):
    width, stem, bar = 94, quiet_stroke(w, 16.4), w.by_bar(14.8)
    top, bottom = 89.2, 7.6
    line = [(0, top, 0), (30, top, 7), (62, bottom, 7), (width, bottom, 0)]
    end = w.by_bar(6.4)
    return Outline(stroke(line, [bar, stem, bar], (end, end), (end, end)),
                   box(57, top - bar / 2, width, top + bar / 2, end)), width


def inset(points, distance):
    """a closed line of clockwise points (x, y), every side moved inwards by this distance"""
    out = []
    for i, (x, y) in enumerate(points):
        before, after = points[i - 1], points[(i + 1) % len(points)]
        length, next_length = math.hypot(x - before[0], y - before[1]), math.hypot(after[0] - x, after[1] - y)
        ax, ay = (x - before[0]) / length, (y - before[1]) / length  # the direction into the point
        bx, by = (after[0] - x) / next_length, (after[1] - y) / next_length  # and out of it
        along = distance * (ax * bx + ay * by - 1) / (ax * by - ay * bx)
        out.append((x + distance * ay - ax * along, y - distance * ax - ay * along))
    return out


@glyph('⇧')
def shift(w):
    """an arrow drawn as a line of one thickness round an open middle"""
    width = w.at(102, regular=102, black=106)
    wings = w.at(41, regular=41, black=38.4)  # how high the head starts
    stem = w.at(45.6, regular=42.6, black=46.6)
    thickness = w.at(13.4, regular=9.8, black=15)
    left, right = width / 2 - stem / 2, width / 2 + stem / 2
    points = [(0, wings), (width / 2, 100.5), (width, wings), (right, wings), (right, 0), (left, 0), (left, wings)]
    wing, tip = (11, 11, .56), (10, 10, .6)
    outside = [wing, tip, wing, 3, 7, 7, 3]
    wing, tip = (5.4, 5.4, .5), (5, 5, .6)
    inside = [wing, tip, wing, 2, 3.4, 3.4, 2]
    outline = Outline([(*point, corner) for point, corner in zip(points, outside)])
    counter = [(*point, corner) for point, corner in zip(inset(points, thickness), inside)]
    return outline.cut(counter, handle=HANDLE), width


# ---------- spacing
SIDES = {
    '← ↔ ↵ ↑ ↓ ↗ ↘ ↙ ↖': (6, 6),
    '✓': (4, 4),
    '✕': (4.4, 4.4),
    '● ○': (7, 7),
    '■ □': (9, 9),
    '▲ ▼ ★': (3.6, 3.6),
    '▶': (8, 4),
    '◀': (4, 8),
    '⌘': (6.4, 6.4),
    '⌥': (5.6, 5.6),
    '⇧': (1.4, 1.4),
}
KERN = [
    ('✓', '” ’', 5),
    ('⌥', 'A V J', 3),
]
