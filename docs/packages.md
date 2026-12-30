# Packages

| Package | Take it when |
| --- | --- |
| [`@softstone/ui`](../ui/README.md) | you build an app with React |
| [`@softstone/icons`](../icons/README.md) | you need icons, in React or as svg files |
| [`@softstone/fonts`](../fonts/README.md) | you want the typefaces, self-hosted |
| [`@softstone/tokens`](../tokens/README.md) | you build components of your own, a website, or work in a design tool |

## How they fit together

```
 @softstone/tokens    @softstone/icons    @softstone/fonts
         :                    :                   |
         :....................:...................|
                              |
                       @softstone/ui
```

- tokens, icons and fonts know nothing of each other. A website can take two of them and leave the rest
- ui stands on the others. Today that is fonts only, the solid line. The dotted ones come with the restyle
- Nothing points up, and nothing here knows an app that is built with it. `npm run boundaries` checks that

All four carry the same version. Take them at the same version and they fit.

## Fonts

`@softstone/ui` brings Inter and JetBrains Mono by itself. If you also want softstone display for headlines, import it alone:

```css
@import "@softstone/fonts/softstone-display.css";
```

`@softstone/tokens` only names the families. With tokens alone, you load the fonts.

## Icons

The components draw lucide icons inside. You can put icons of `@softstone/icons` into them all the same: a Button sizes and colors whatever svg it gets. In one row, use one set.

## ui and tokens on one page

Do not do this yet. The components still have values of their own, and some of them have the same names as tokens: `--radius-lg`, `--text-sm`, `--font-display`, `--elevation-raised` and others. If both files are loaded, the tokens win and the components change their corners, their sizes and their font.

The two also switch between light and dark in different ways, see [theming](theming.md).

What you can do today:

- With ui, style your own parts with the names ui brings: `var(--bg-surface)`, or `bg-bg-surface` with [its Tailwind theme](../ui/README.md#with-tailwind-4)
- Without ui, use tokens
- With both, take single values from TypeScript: `import { roles } from "@softstone/tokens"` loads no css

The restyle of the components removes this section.
