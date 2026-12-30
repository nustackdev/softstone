# Getting started

> The packages are not on npm yet. Until 0.1.0 is out you can look at everything in this repo, as the [README](../README.md#see-it-here) says.

| You want | Go to |
| --- | --- |
| an app with ready components | [ui, step by step](../ui/README.md#start) |
| only the icons | [icons in React](../icons/README.md#use-it-in-react), or [as svg files](../icons/README.md#use-the-svgs) |
| only the typefaces | [fonts in css](../fonts/README.md#use-it) |
| components of your own on our values | [tokens in css](../tokens/README.md#in-css), [with Tailwind](../tokens/README.md#with-tailwind-4) |
| the values in a design tool | [the DTCG files](../tokens/README.md#in-design-tools) |
| softstone display on your computer | [install the otf files](../fonts/softstone-display/README.md#use-it) |

What you need: React 19 for the components, React 18 or 19 for the icons, nothing for tokens and fonts. Tailwind 4 is welcome and never required.

The packages are ES modules with types. Their css is meant for a bundler, such as Vite, Next.js or webpack.

The steps of the ui README are run by a test, in a new app, with every change to this repo. If they fail for you, something about your setup is different, and we would like to know what.

Next: [theming](theming.md), and [which packages go together](packages.md).
