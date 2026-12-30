// @softstone/ui/code: source code, read or edited.
//
// An entry of its own because it brings CodeMirror. The grammar of each
// language loads the first time it is used.

export { Code, type CodeProps } from "./components/content/code";
export { loadLanguage } from "./lib/code/languages";
export { codeHighlight, codeTheme } from "./lib/code/theme";
