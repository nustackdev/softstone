// @softstone/ui/markdown: a markdown document, read or edited in place.
//
// An entry of its own because it brings ProseMirror, and CodeMirror for the
// code fences. Beside the component it has the parts for building on it: the
// codec (markdown to a document and back), the schema, and the handle that
// drives one editor from outside.

export { Markdown, type MarkdownProps } from "./components/content/markdown";
export type {
	Cut,
	FocusAt,
	IntentListener,
	LeaveDir,
	MarkdownHandle,
	MarkdownIntent,
} from "./lib/markdown/handle";
export type { Markdown as MarkdownCodec, Parsed, SourceMap } from "./lib/markdown/markdown";
export { createMarkdown, markdown } from "./lib/markdown/markdown";
export { placeholder as prosePlaceholder, proseInputRules } from "./lib/markdown/rules";
export type { ProseClasses, ProseSchema } from "./lib/markdown/schema";
export { createProseSchema, proseRecipes, proseSchema, safeUrl } from "./lib/markdown/schema";
