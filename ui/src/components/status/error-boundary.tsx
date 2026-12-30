// ErrorBoundary: keeps a render error local.
//
// React unmounts the whole root when a render throws and nothing catches it,
// so one broken part would blank the page. Around that part, a boundary shows
// a labeled error box in its place and the rest of the page stays live.

import { Component, type ReactNode } from "react";

export type ErrorBoundaryProps = {
	/** What failed, eg "Revenue chart". Shown before the message. */
	label: string;
	children: ReactNode;
};
type State = { message: string | null };

export class ErrorBoundary extends Component<ErrorBoundaryProps, State> {
	state: State = { message: null };

	static getDerivedStateFromError(error: unknown): State {
		return { message: error instanceof Error ? error.message : String(error) };
	}

	render(): ReactNode {
		if (this.state.message !== null) {
			return (
				<div className="rounded border border-status-danger-line bg-status-danger-wash p-3 text-sm font-mono text-status-danger">
					{this.props.label}: {this.state.message}
				</div>
			);
		}
		return this.props.children;
	}
}
