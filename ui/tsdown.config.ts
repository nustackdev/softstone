import { defineConfig } from "tsdown";

// One file out per file in, so a bundler drops every component an app does not
// use, and the types sit beside the code. Dependencies are never inlined: one that ends up
// in the output, types included, fails the build.
//
// The styles are built after this by Tailwind (`npm run build:css`), since this
// build starts by emptying dist/.
export default defineConfig({
	entry: ["src/index.ts", "src/touch.ts", "src/chart.ts", "src/code.ts", "src/markdown.ts"],
	format: "esm",
	platform: "browser",
	target: "es2022",
	unbundle: true,
	dts: true,
	sourcemap: true,
	deps: { onlyBundle: [] },
	copy: ["src/styles.css", "src/theme.css"],
	outputOptions: {
		// Node wants the extension, lucide types the path without it.
		paths: { "lucide-react/dynamicIconImports": "lucide-react/dynamicIconImports.mjs" },
		// React Server Components: whatever renders or holds state runs on the
		// client. Plain modules (class names, formatters) stay usable on both sides.
		banner: ({ fileName, imports }) =>
			fileName.endsWith(".js") && imports.some((id) => id === "react" || id.startsWith("react/"))
				? '"use client";'
				: "",
	},
});
