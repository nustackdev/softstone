"""Writes the svgs and the catalogue.

    uv run python -m softstone_icons.build                  every icon: svg/outlined, svg/filled and catalogue.json
    uv run python -m softstone_icons.build bell mail        only the svgs of these
    uv run python -m softstone_icons.build ... --to /tmp/x  the svgs into another folder"""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from softstone_icons.library import ROOT, STATES, load, names
from softstone_icons.pen import path_data

OUT = ROOT / 'svg'
CATALOGUE = ROOT / 'catalogue.json'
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
    """the json for products: what every icon is called, where it belongs and which words find it, a line for each"""
    about = {e.name: {'category': e.category, 'tags': e.tags} for e in map(load, names())}
    return '{\n' + ',\n'.join(f'  "{name}": {json.dumps(entry)}' for name, entry in about.items()) + '\n}\n'


def main():
    options = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    options.add_argument('names', nargs='*')
    options.add_argument('--to', type=Path, default=OUT)
    given = options.parse_args()
    some = given.names or names()
    write(some, given.to)
    print(f'{len(some)} icons, both states, in {given.to}')
    if not given.names and given.to == OUT:
        CATALOGUE.write_text(catalogue())
        print(f'what they are called, in {CATALOGUE}')


if __name__ == '__main__':
    main()
