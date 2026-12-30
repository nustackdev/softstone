# @softstone/icons

The icons of the [softstone](../README.md) design system: 1500 of them, outlined and filled. One curve at the core, a few laws, and every icon composed from them. Warm comes from the curve, reliable from balance: weight, white and size agree, and nothing pulls.

![the icons, outlined and filled](proofs/icons.png)

## Install

```sh
npm install @softstone/icons
```

## Use it in React

```tsx
import { Bell, Trash2 } from "@softstone/icons";

<Trash2 />
<Bell filled size={20} />
<Bell aria-label="Notifications" />
```

| Prop | |
|---|---|
| `filled` | the filled state: selected or on. Outlined is the default. Both share one outer shape, so switching looks like the icon fills in |
| `size` | width and height, in px or as a css length. 16 by default |
| everything else | goes to the `svg`: `className`, `style`, `onClick`, `ref` and so on |

- **Color** is that of the text around it
- **Screen readers** skip an icon, because the label next to it says enough. One that stands alone needs an `aria-label` or `aria-labelledby`, then it is announced as an image
- **Size of your bundle:** each icon is a module of its own, a bundler takes only those you import

React 18 and 19 work.

### Names

The names are those of [lucide](https://lucide.dev), so `trash-2` here stands for `trash-2` there. A component is its name in PascalCase: `trash-2` is `Trash2`, `arrow-down-a-z` is `ArrowDownAZ`.

Some of these hide something the browser already has: `Map`, `File`, `Image`, `History`, `Infinity`, `Navigation`, `Option`. So every icon goes out under a second name, with `Icon` at the end. Use it for those:

```tsx
import { ImageIcon, MapIcon } from "@softstone/icons";
```

## Use the svgs

```js
import trash from "@softstone/icons/svg/outlined/trash-2.svg";
import trashFilled from "@softstone/icons/svg/filled/trash-2.svg";
```

What you get depends on your bundler, most give the url of the file. An svg is one path in a box of 24, in the color of the text around it when it stands in the html:

```html
<svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="..."/></svg>
```

## Find an icon

`@softstone/icons/catalogue.json` holds the category and the search words of every icon:

```json
"trash-2": {"category": "things", "tags": ["delete", "remove", "bin", "garbage"]}
```

To see them all, download [specimen/index.html](specimen/index.html) and open it in a browser. It is one file and works offline.

## Use them well

They are made for 16 px next to labels of 13 and 14 px, and for 20 and 24. They hold when they are large too. Do not stretch them, do not add a stroke, and do not mix them with icons of another set in one row.

---

The rest of this page is for people who draw the icons. They come from the same curve as the typeface [softstone display](../fonts/softstone-display/README.md).

## What is drawn

[docs/list.md](docs/list.md) names the icons the set will have. An icon is a **draft** when it is drawn and passes the check, and **approved** when it went through [the whole loop](docs/loop.md). Only approved ones are locked and safe to build on. What is where today:

```sh
uv run python -m softstone_icons.plan
```

## Build and test

The icons are drawn in Python. You need [uv](https://docs.astral.sh/uv/). Run the commands in this folder, `icons/`.

```sh
uv run python -m softstone_icons.build         # all icons: svg/outlined, svg/filled and catalogue.json
uv run python -m softstone_icons.check         # does every icon keep the laws that can be measured
uv run pytest -q tests                         # nothing approved has moved, the files are current, the check finds what it should
uv run python specimen/build.py                # specimen/index.html and the pictures of docs/laws.md
uv run python proofs/render.py all             # pictures to judge by, in proofs/out; needs Chrome
```

The React components are made from the svgs, never by hand. You need node, and `npm install` in the root of the repo:

```sh
npm run build       # writes a component for each svg to react/icons, and builds them into dist
npm test            # every svg has its component, with the same paths
```

How to draw an icon is in [docs/guide.md](docs/guide.md), how to change an approved one in [CONTRIBUTING.md](CONTRIBUTING.md).

## Where things are

| Folder | Holds |
|---|---|
| `svg/` | the finished files, outlined and filled |
| `catalogue.json` | category and search words of every icon, written by the build |
| `react/` | the component, and the script that makes one for each svg |
| `sources/softstone_icons/icons/` | the drawings, one file for each icon with everything that is said about it |
| `sources/softstone_icons/` | the pen, the shared parts, the build and the check |
| `docs/` | how the set works and why |
| `specimen/` | the page that shows the set |
| `proofs/` | pictures for judging icons: next to lucide, variations, blind sheets |
| `reference/` | the lucide icons of the list, with their license |
| `tests/` | the lock on approved icons, and tests of the tools and the components |

To understand the design, read in this order:

1. [laws.md](docs/laws.md): the voice, the curve, the laws
2. [guide.md](docs/guide.md): how to draw by them, with numbers and mistakes
3. [loop.md](docs/loop.md): how an icon gets approved
4. [list.md](docs/list.md) and [batches.md](docs/batches.md): what will be drawn, and in which order
5. [decisions.md](docs/decisions.md): what was decided, and why

## Status

All 1500 icons of the list are approved and locked.

## License

Proprietary, all rights reserved. Copyright 2026 Gor Arakelyan. The products of nustack may ship the icons as part of them. See [LICENSE](LICENSE). The lucide icons in `reference/` keep [their own license](reference/LICENSE).
