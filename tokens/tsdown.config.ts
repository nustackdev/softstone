import { defineConfig } from "tsdown";

export default defineConfig({
	entry: ["src/index.ts", "src/generator.ts"],
	platform: "neutral",
	dts: true,
});
