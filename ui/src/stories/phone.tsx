// A phone-sized frame for the app chrome stories: 375 wide, a phone's height,
// on a desktop page. It is a containing block for `fixed` (the transform), so
// a Screen or a toast inside stays inside it, the way it would on a
// phone. On a phone-sized viewport (the touch shots) it is the whole screen.
//
// The stories keep where they are in the hash of the page, so a story's own
// url stays put. `pushStep` adds an entry, so there is somewhere to go back to
// and AppBarBack shows.

import type * as React from "react";
import { useSyncExternalStore } from "react";
import { browserNavigation } from "../lib/navigation/browser";
import { cn } from "../lib/utils";

export function Phone({ children, className }: { children: React.ReactNode; className?: string }) {
	return (
		<div
			data-story-phone=""
			className={cn(
				"relative mx-auto my-6 h-[760px] w-[375px] overflow-hidden rounded-xl border border-border-default",
				"[transform:translateZ(0)]",
				"max-sm:my-0 max-sm:h-dvh max-sm:w-full max-sm:rounded-none max-sm:border-0",
				className,
			)}
		>
			{children}
		</div>
	);
}

/** The hash of the page, rendering again on every move. */
export function useHash(): string {
	return useSyncExternalStore(browserNavigation.subscribe, () => window.location.hash);
}

/** Push this page again with `step` in the hash: one more entry to go back over. */
export function pushStep(step: string): void {
	const { pathname, search } = window.location;
	browserNavigation.push(`${pathname}${search}#${step}`);
}
