"""Writes the svgs.

    uv run python -m nuglyph.build                    every icon, svg/outlined and svg/filled
    uv run python -m nuglyph.build bell mail          only these
    uv run python -m nuglyph.build --catalogue FILE   names, tags, categories and status of all as json, for a product
    uv run python -m nuglyph.build ... --to /tmp/x    into another folder"""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor
from functools import cache
from pathlib import Path

from nuglyph.library import ROOT, STATES, load, names
from nuglyph.pen import path_data

OUT = ROOT / 'svg'
SVG = ('<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="currentColor">'
       '<path d="{}"/></svg>\n')


@cache
def paths(name):
    """the d of both states"""
    return tuple(path_data(load(name).icon.draw(state == 'filled')) for state in STATES)


def every_path(some):
    """{name: both paths}, drawn at the same time"""
    if len(some) < 12:
        return {n: paths(n) for n in some}
    with ProcessPoolExecutor() as pool:
        return dict(zip(some, pool.map(paths, some, chunksize=4)))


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
