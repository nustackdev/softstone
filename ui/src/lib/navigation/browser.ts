// The default navigation adapter: the browser's own history, for an app that
// has no router to pass to NavigationProvider (./navigation.tsx).
//
// Beside what the components need it can `push` and `replace`, which is all a
// small app needs to move between its pages, and it has the two moves an app
// with marks runs into:
//   - `dropMark(key, then)` leaves a mark and then navigates, so following a
//     link out of a marked entry reads [A, B] in the history, never
//     [A, A + mark, B] where back from B would bring the mark again
//   - `settleMarks()` drops the marks a reload or a deep link lands on: there
//     is nothing of this page under such an entry, so they are stale
//
// It only listens once something subscribes, asks or moves, so importing it
// costs nothing and an app with its own adapter never wakes it.
//
// It hears moves it did not make: a back or a forward is a popstate, and a
// `pushState` from other code is a `currententrychange` where the browser has
// the Navigation API. Where it does not, such a push goes unheard until the
// next move, one more reason for an app with a router to pass it.

import { resolveHref } from "../anchor";
import { BACK_TIMEOUT_MS, type NavigationAdapter } from "./adapter";
import {
	type Entry,
	hasMark,
	type MoveKind,
	sameEntry,
	startTrail,
	stepTrail,
	type Trail,
	trailHasBack,
	withMark,
	withoutMark,
	withoutMarks,
} from "./history-model";

/** The browser's history as an adapter, with what a small app needs to move by itself. */
export interface BrowserNavigation extends NavigationAdapter {
	/**
	 * A new entry at `url`, relative ones resolved against the page. The entry
	 * the page is on already: nothing. Another origin: the page leaves for it.
	 */
	push(url: string): void;
	/** `url` in place of the current entry. */
	replace(url: string): void;
	/** Leave the mark `key`, then run `then` (a navigation) once the page has left it. */
	dropMark(key: string, then?: () => void): void;
	/** Drop the marks a reload or a deep link landed on. For the app's first render. */
	settleMarks(): void;
}

// The part of the Navigation API used here, which TypeScript's DOM types do
// not have yet.
type EntryChange = Event & { navigationType: string | null };
type NavigationApi = {
	addEventListener(type: "currententrychange", fn: (event: EntryChange) => void): void;
};

/** One adapter with a back trail of its own. An app wants the shared one, `browserNavigation`. */
export function createBrowserNavigation(): BrowserNavigation {
	const listeners = new Set<() => void>();
	let current: Entry | null = null;
	let trail: Trail | null = null;

	const isBrowser = typeof window !== "undefined";

	function readEntry(): Entry {
		const { pathname, search, hash } = window.location;
		return { url: pathname + search + hash, state: window.history.state ?? null };
	}

	// One move, taken once however many events tell of it.
	function moved(kind: MoveKind): void {
		const entry = readEntry();
		if (current && sameEntry(current, entry)) return;
		trail = stepTrail(trail ?? startTrail(entry), kind, entry);
		current = entry;
		for (const listener of [...listeners]) listener();
	}

	function listen(): void {
		if (current || !isBrowser) return;
		current = readEntry();
		trail = startTrail(current);
		window.addEventListener("popstate", () => moved("pop"));
		const api = (window as { navigation?: NavigationApi }).navigation;
		api?.addEventListener("currententrychange", (event) => {
			// A traversal is left to its popstate, so both agree on when it landed.
			if (event.navigationType === "push" || event.navigationType === "replace") {
				moved(event.navigationType);
			}
		});
	}

	function state(): unknown {
		return isBrowser ? window.history.state : null;
	}

	function write(kind: "push" | "replace", url: string, state: unknown): void {
		listen();
		const target = resolveHref(url);
		if (!target) return;
		if (target.origin !== window.location.origin) {
			if (kind === "push") window.location.assign(target.href);
			else window.location.replace(target.href);
			return;
		}
		const next = { url: target.pathname + target.search + target.hash, state };
		if (sameEntry(next, readEntry())) return;
		if (kind === "push") window.history.pushState(state, "", next.url);
		else window.history.replaceState(state, "", next.url);
		moved(kind);
	}

	function canGoBack(): boolean {
		listen();
		return trail !== null && trailHasBack(trail);
	}

	function subscribe(listener: () => void): () => void {
		listen();
		listeners.add(listener);
		return () => {
			listeners.delete(listener);
		};
	}

	function back(): void {
		listen();
		window.history.back();
	}

	// Back one entry, then `then` once it has landed. A back whose popstate
	// never comes (something else took the move) still runs it.
	function backThen(then: () => void): void {
		back();
		const run = () => {
			window.removeEventListener("popstate", run);
			clearTimeout(timer);
			then();
		};
		// Added after our own listener, so the trail has stepped back by then.
		window.addEventListener("popstate", run);
		const timer = setTimeout(run, BACK_TIMEOUT_MS);
	}

	return {
		subscribe,
		path: () => (isBrowser ? window.location.pathname : "/"),
		canGoBack,
		back,
		hasMark: (key) => hasMark(state(), key),
		pushMark(key) {
			if (!hasMark(state(), key)) write("push", readEntry().url, withMark(state(), key));
		},
		dropMark(key, then) {
			if (!hasMark(state(), key)) {
				then?.();
			} else if (canGoBack()) {
				if (then) backThen(then);
				else back();
			} else {
				write("replace", readEntry().url, withoutMark(state(), key));
				then?.();
			}
		},
		push: (url) => write("push", url, null),
		replace: (url) => write("replace", url, null),
		settleMarks() {
			if (isBrowser) write("replace", readEntry().url, withoutMarks(state()));
		},
	};
}

/**
 * The browser's history, what the components use without a NavigationProvider.
 * An app with no router moves with its `push` and `replace`.
 */
export const browserNavigation: BrowserNavigation = createBrowserNavigation();
