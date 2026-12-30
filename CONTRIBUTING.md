# Contributing

Bugs, questions and ideas are welcome as [issues](https://github.com/nustackdev/softstone/issues). For anything larger than a fix, open one before you write code, so we agree on the way first. What you contribute comes under the [license](README.md#license) of the part you change.

## Set up

You need Node 22.18 or newer. For the icons and the typeface also [uv](https://docs.astral.sh/uv/), which brings Python.

```sh
npm install
npx playwright install firefox   # for the tests that need a browser
npm run storybook
```

## Where things are

| Folder | Holds | How to change it |
| --- | --- | --- |
| `ui/` | the React components | [add a component](docs/add-a-component.md) |
| `tokens/` | the values, and the code that computes the colors | [changing a value](tokens/README.md#changing-a-value) |
| `icons/` | the drawings of the icons, in Python | [icons/CONTRIBUTING.md](icons/CONTRIBUTING.md) |
| `fonts/softstone-display/` | the drawings of the letters, in Python | [its CONTRIBUTING.md](fonts/softstone-display/CONTRIBUTING.md) |
| `fonts/inter/`, `fonts/jetbrains-mono/` | the files as their makers release them | never by hand |
| `docs/` | what is true for all of them | |
| `scripts/` | the checks and the release | |

Built files that are kept in the repo (`tokens/generated`, `icons/svg`, `icons/catalogue.json`, the fonts, the specimens) are never edited. Change the source, build, and commit both.

## Check

Run in the root:

```sh
npm run check              # lint and format, what may import what, one version
npm run typecheck
npm test
npm run build
npm run packages:check     # the packages as npm and TypeScript will see them
npm run test:app           # follows the README of ui in a new app, takes about a minute
```

`npx biome check --write .` repairs format and imports. The checks of the icons and the typeface are in their own docs. [checks.yml](.github/workflows/checks.yml) runs all of it on every push and pull request.

## Commit

- Small steps, each of them working
- One short title that starts with a verb: Add, Edit, Move, Remove
- Whatever a user of the packages notices gets a line in the [changelog](CHANGELOG.md)

## Write

Plain words and short sentences, the point first. Say a thing in one place and link to it from the others.
