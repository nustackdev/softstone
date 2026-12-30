// Anchors: the one way the kit turns an href and a target into a real <a>.
//
// Everything that navigates is a real anchor, so cmd-click, copy link and an
// app's own router all work. `anchorProps` is the attribute set they share:
// only `_blank` opens elsewhere, and it always carries `noopener noreferrer`.
// Anything else is the page's own tab.
//
// `matchesPath` answers what a nav item asks of its href: is it the page on
// screen, or one above it.

export type AnchorTarget = "_self" | "_blank";

export type AnchorProps = {
	href: string | undefined;
	target: "_blank" | undefined;
	rel: "noopener noreferrer" | undefined;
};

/** The <a> attributes for `href` and `target`. An empty href is no href. */
export function anchorProps(href: string, target?: string | null): AnchorProps {
	const blank = target === "_blank";
	return {
		href: href === "" ? undefined : href,
		target: blank ? "_blank" : undefined,
		rel: blank ? "noopener noreferrer" : undefined,
	};
}

/** `href` resolved against the page, or null for an empty or unparseable one. */
export function resolveHref(href: string): URL | null {
	if (href === "") return null;
	try {
		return new URL(href, window.location.href);
	} catch {
		return null;
	}
}

/** A pathname without its trailing slash, "/" kept as is. */
function trimSlash(path: string): string {
	return path.length > 1 && path.endsWith("/") ? path.slice(0, -1) : path;
}

/**
 * Whether `href` names the page at `pathname`, or one above it unless `exact`:
 * "/docs" matches "/docs/intro". "/" only ever matches itself.
 */
export function matchesPath(href: string, pathname: string, exact = false): boolean {
	const url = resolveHref(href);
	if (!url || url.origin !== window.location.origin) return false;
	const want = trimSlash(url.pathname);
	const here = trimSlash(pathname);
	if (want === here) return true;
	if (exact || want === "/") return false;
	return here.startsWith(`${want}/`);
}
