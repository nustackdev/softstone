import { defineConfig } from "tsdown";

// The sources name the private design document behind each value (`source`, see README.md). The names help
// nobody who installs the package, so the build blanks them, as src/emit/dtcg.ts does for the json.
const DOCUMENT_NAME = /(["`])\d\d-[a-z-]+(?:\/[^"`\n]*|\.md)\1/g;

export default defineConfig({
	entry: ["src/index.ts", "src/generator.ts"],
	platform: "neutral",
	dts: true,
	plugins: [
		{
			name: "blank-document-names",
			transform: (code, id) =>
				/\/src\/(document|foundations)\//.test(id) ? code.replace(DOCUMENT_NAME, '""') : null,
		},
	],
});
