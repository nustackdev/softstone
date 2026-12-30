// CopyButton: the corner copy affordance of a read-only surface: code
// blocks, markdown code fences, and JsonView. Never a hover reveal, so it is
// there on touch as on desktop, with the 44px tap area of the control base.

import { Check, Copy } from "lucide-react";
import { useCallback, useState } from "react";

import { copyText } from "../../lib/clipboard";
import { control } from "../../lib/recipes";
import { cn } from "../../lib/utils";

export interface CopyButtonProps {
	/** What lands on the clipboard. */
	text: string;
	/** Its accessible name: what it copies. */
	label?: string;
}

/** Copies `text`. Stands in the top corner of the nearest positioned box. */
export function CopyButton({ text, label = "Copy code" }: CopyButtonProps) {
	const [copied, setCopied] = useState(false);
	const copy = useCallback(() => {
		void copyText(text).then((ok) => {
			if (!ok) return;
			setCopied(true);
			// Reset after a brief acknowledgement window.
			window.setTimeout(() => setCopied(false), 1200);
		});
	}, [text]);
	return (
		<button
			type="button"
			onClick={copy}
			aria-label={copied ? "Copied" : label}
			className={cn(
				control.base,
				"absolute top-1.5 right-1.5 inline-flex size-6 items-center justify-center",
				"rounded-sm text-text-secondary bg-bg-elevated border border-border-subtle",
				"hover:text-text-primary hover:bg-bg-hover active:bg-bg-press",
				"focus-visible:outline-none focus-ring",
			)}
		>
			{copied ? <Check className="size-3.5 text-status-ok" /> : <Copy className="size-3.5" />}
		</button>
	);
}
