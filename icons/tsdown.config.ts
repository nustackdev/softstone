import { defineConfig } from "tsdown";

// One file for each icon, so a bundler takes only those an app imports.
export default defineConfig({
	entry: ["react/index.ts"],
	platform: "neutral",
	unbundle: true,
	dts: true,
});
