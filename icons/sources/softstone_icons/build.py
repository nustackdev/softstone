"""Writes the svgs.

    uv run python -m softstone_icons.build                    every icon, svg/outlined and svg/filled
    uv run python -m softstone_icons.build bell mail          only these
    uv run python -m softstone_icons.build --catalogue FILE   names, tags, categories and status of all as json
    uv run python -m softstone_icons.build ... --to /tmp/x    into another folder"""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from softstone_icons.library import ROOT, STATES, load, names
from softstone_icons.pen import path_data

OUT = ROOT / 'svg'
SVG = ('<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="currentColor">'
       '<path d="{}"/></svg>\n')


DRAWN = {}      # {name: the d of both states}, so nothing is drawn twice in a run


def paths(name):
    """the d of both states"""
    if name not in DRAWN:
        DRAWN[name] = tuple(path_data(load(name).icon.draw(state == 'filled')) for state in STATES)
    return DRAWN[name]


def every_path(some):
    """{name: both paths}, drawn at the same time"""
    missing = [name for name in some if name not in DRAWN]
    if len(missing) >= 12:
        with ProcessPoolExecutor() as pool:
            DRAWN.update(zip(missing, pool.map(paths, missing, chunksize=4)))
    return {name: paths(name) for name in some}


def write(some, to=OUT):
    for name, both in every_path(some).items():
        for state, data in zip(STATES, both):
            file = Path(to) / state / f'{name}.svg'
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(SVG.format(data))


def catalogue():
    entries = map(load, names())
    return {e.name: {'lucide': e.lucide, 'category': e.category, 'tags': e.tags, 'status': e.status} for e in entries}


def main():
    options = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    options.add_argument('names', nargs='*')
    options.add_argument('--to', default=OUT)
    options.add_argument('--catalogue', metavar='FILE')
    given = options.parse_args()
    if given.catalogue:
        Path(given.catalogue).write_text(json.dumps(catalogue(), indent=1) + '\n')
        return
    some = given.names or names()
    write(some, given.to)
    print(f'{len(some)} icons, both states, in {given.to}')


if __name__ == '__main__':
    main()
