// The decisions behind ./browser.ts, with no React and no window, so they can
// be tested as plain functions: when two entry states are the same, the back
// trail, and the marks an entry carries.
//
// The back trail answers "would a back stay inside the app". The browser
// does not say: its history length counts entries of other sites and entries
// ahead of this one, and a deep link or a fresh load stands on an entry with
// nothing of the app under it. So the page keeps its own trail: the entries
// it has stood on since it loaded, and where it stands along them. A push
// adds one after where it stands (dropping what was ahead, as the browser
// does), a replace swaps the one it stands on, a pop lands on the nearest
// neighbour it matches. A pop it cannot place (a jump past what it saw, an
// entry from before a reload) starts the trail over there, so back is not
// offered until the next push. Erring that way leaves the browser's own back,
// never an in-app back that leaves the app.
//
// The marks live together under one key of the entry's state (MARKS_KEY),
// beside whatever else the state holds, so they can all be found and dropped
// without knowing their names.

/** Structural equality for structured-clone-safe values, by identity for the rest. */
export function sameState(a: unknown, b: unknown): boolean {
	if (Object.is(a, b)) return true;
	if (a == null || b == null) return (a ?? null) === (b ?? null);
	if (typeof a !== "object" || typeof b !== "object") return false;
	if (Array.isArray(a)) {
		if (!Array.isArray(b) || a.length !== b.length) return false;
		return a.every((v, i) => sameState(v, b[i]));
	}
	if (Array.isArray(b)) return false;
	const pa = Object.getPrototypeOf(a);
	if ((pa !== Object.prototype && pa !== null) || Object.getPrototypeOf(b) !== pa) return false;
	const ka = Object.keys(a);
	const kb = Object.keys(b);
	if (ka.length !== kb.length) return false;
	const ob = b as Record<string, unknown>;
	return ka.every(
		(k) => Object.hasOwn(ob, k) && sameState((a as Record<string, unknown>)[k], ob[k]),
	);
}

// -- Back trail ---------------------------------------------------------------

/** A history entry: its url (path, query and hash) and the state that rides with it. */
export type Entry = { url: string; state: unknown };

/** What a move did: added an entry, replaced the current one, or traversed. */
export type MoveKind = "push" | "replace" | "pop";

/** The entries the page has stood on, oldest first, and where it stands. */
export type Trail = { entries: readonly Entry[]; at: number };

export function sameEntry(a: Entry, b: Entry): boolean {
	return a.url === b.url && sameState(a.state ?? null, b.state ?? null);
}

/** A trail standing on `entry` alone: a fresh load. */
export function startTrail(entry: Entry): Trail {
	return { entries: [entry], at: 0 };
}

/**
 * The trail after a move of `kind` to `entry`. A pop lands on the nearest
 * entry it matches, the one under before the one ahead; one it matches
 * nowhere starts the trail over.
 */
export function stepTrail(trail: Trail, kind: MoveKind, entry: Entry): Trail {
	const { entries, at } = trail;
	if (kind === "push") return { entries: [...entries.slice(0, at + 1), entry], at: at + 1 };
	if (kind === "replace") return { entries: entries.map((e, i) => (i === at ? entry : e)), at };
	for (let d = 1; d < entries.length; d++) {
		if (at - d >= 0 && sameEntry(entries[at - d], entry)) return { entries, at: at - d };
		if (at + d < entries.length && sameEntry(entries[at + d], entry)) {
			return { entries, at: at + d };
		}
	}
	return startTrail(entry);
}

/** Whether the trail has an entry of the app under the one it stands on. */
export function trailHasBack(trail: Trail): boolean {
	return trail.at > 0;
}

// -- Marks --------------------------------------------------------------------

/** The key of the entry state that holds its marks. */
export const MARKS_KEY = "softstoneMarks";

function plain(value: unknown): value is Record<string, unknown> {
	return !!value && typeof value === "object" && !Array.isArray(value);
}

function marksOf(state: unknown): Readonly<Record<string, unknown>> {
	const marks = plain(state) ? state[MARKS_KEY] : undefined;
	return plain(marks) ? marks : {};
}

/** Whether `state` carries the mark `key`. */
export function hasMark(state: unknown, key: string): boolean {
	return Object.hasOwn(marksOf(state), key);
}

/**
 * `state` with the mark `key`, the rest kept as it was. A state that is not a
 * plain object has no room for marks and is dropped for one.
 */
export function withMark(state: unknown, key: string): unknown {
	return {
		...(plain(state) ? state : null),
		[MARKS_KEY]: { ...marksOf(state), [key]: true },
	};
}

/** `state` without the mark `key`, the rest kept as it was. Null when nothing is left. */
export function withoutMark(state: unknown, key: string): unknown {
	if (!hasMark(state, key)) return state ?? null;
	const { [key]: _dropped, ...marks } = marksOf(state);
	if (Object.keys(marks).length === 0) return withoutMarks(state);
	return { ...(state as object), [MARKS_KEY]: marks };
}

/** `state` without any mark, the rest kept as it was. Null when nothing is left. */
export function withoutMarks(state: unknown): unknown {
	if (!plain(state) || !(MARKS_KEY in state)) return state ?? null;
	const { [MARKS_KEY]: _marks, ...rest } = state;
	return Object.keys(rest).length ? rest : null;
}
