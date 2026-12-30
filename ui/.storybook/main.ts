// Storybook for @softstone/ui.
//
// A component's stories live next to it, in src/components/<group>/, and carry
// the group in their title. src/stories/ holds what is about more than one
// component: the docs pages (tokens, type, space, motion, overlays), the
// behaviors, and the kitchen sink.

import type { StorybookConfig } from "@storybook/react-vite";
import tailwindcss from "@tailwindcss/vite";
import { mergeConfig } from "vite";

const config: StorybookConfig = {
	stories: [
		"../src/stories/*.mdx",
		"../src/stories/**/*.stories.@(ts|tsx)",
		"../src/components/*/*.stories.@(ts|tsx)",
	],
	addons: ["@storybook/addon-docs", "@storybook/addon-a11y", "@storybook/addon-themes"],
	framework: {
		name: "@storybook/react-vite",
		options: {},
	},
	core: { disableTelemetry: true },
	typescript: {
		reactDocgen: "react-docgen-typescript",
	},
	viteFinal: (base) => mergeConfig(base, { plugins: [tailwindcss()] }),
};

export default config;
