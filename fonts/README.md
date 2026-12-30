# @softstone/fonts

The fonts of the [softstone](../README.md) design system, self-hosted: woff2 files and the css that loads them.

| Font | For | Weights | License |
|---|---|---|---|
| [softstone display](softstone-display/README.md) | names and headlines, from about 20 px up | 400, 500, 600, 700, 900 | being settled, until then [these terms](softstone-display/LICENSE) |
| [Inter](https://github.com/rsms/inter) 4.1 | interface and text | 400, 500, 600, 700 | [SIL Open Font License 1.1](inter/LICENSE) |
| [JetBrains Mono](https://github.com/JetBrains/JetBrainsMono) 2.304 | code | 400, 500, 700 | [SIL Open Font License 1.1](jetbrains-mono/LICENSE) |

## Install

```sh
npm install @softstone/fonts
```

## Use it

All of them:

```css
@import "@softstone/fonts/index.css";
```

Or only those you need:

```css
@import "@softstone/fonts/softstone-display.css";
@import "@softstone/fonts/inter.css";
@import "@softstone/fonts/jetbrains-mono.css";
```

Then use them by name. A browser loads a weight only when the page uses it, and shows the fallback until it is there:

```css
body { font-family: "Inter", system-ui, sans-serif; }
h1 { font: 700 64px/1.1 "softstone display", system-ui, sans-serif; }
code { font-family: "JetBrains Mono", ui-monospace, monospace; }
```

With [`@softstone/tokens`](../tokens/README.md) the families are `--font-interface`, `--font-display` and `--font-code`.

The files have paths of their own, for example to preload the one the first screen needs: `@softstone/fonts/inter/Inter-Regular.woff2`, `@softstone/fonts/softstone-display/softstone-display-Bold.woff2`.

## In this folder

`inter/` and `jetbrains-mono/` hold the files as their makers release them. `softstone-display/` is where our typeface is drawn, with its sources, its docs and the files for a computer (otf and ttf). The package takes only its woff2 files, css and license.
