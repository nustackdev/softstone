/** The component of an icon: its name in PascalCase, as lucide writes it. trash-2 is Trash2, a-arrow-up is AArrowUp. */
export function componentName(icon: string): string {
	return icon.replace(/(?:^|-)(\w)/g, (_, first: string) => first.toUpperCase());
}
