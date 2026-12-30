// The navigation contract: what the components need from the app's router, and
// nothing more. ./navigation.tsx says who uses it and how an app passes its
// own, ./browser.ts is the default.

/** The app's router, as the components see it. */
export interface NavigationAdapter {
	/**
	 * Call `listener` after every move: a new entry, a replaced one, a back or a
	 * forward. Returns the unsubscribe.
	 */
	subscribe(listener: () => void): () => void;
	/** The pathname of the page: "/docs/intro". */
	path(): string;
	/** Whether a back stays inside the app. False on a fresh load or a deep link. */
	canGoBack(): boolean;
	/** One entry back. It may land later. */
	back(): void;
	/** Whether the current entry carries the mark `key`. */
	hasMark(key: string): boolean;
	/** Add an entry for the same url that carries the mark `key`. Marked already: nothing. */
	pushMark(key: string): void;
	/**
	 * Leave the mark `key`: one entry back, or the mark removed in place when
	 * there is no entry of the app to go back to. It may land later. Not marked:
	 * nothing.
	 */
	dropMark(key: string): void;
}

/**
 * How long a move back gets to land, in ms. A surface that slid out ahead of
 * its close goes back to rest after it, in case the router refused the move.
 */
export const BACK_TIMEOUT_MS = 1000;
