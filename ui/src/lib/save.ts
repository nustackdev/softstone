// Change and submit: the two things an editable surface says.
//
// A change is bookkeeping: the value moved and this is it now. The code and
// markdown editors send one at a quiet moment while you type and on blur, the
// way every app with autosave does. A change never runs anything on its own.
//
// A submit is intent: the person pressed the send key (shift+Enter, or Enter
// with `submitOn`). Nothing else submits: not a blur, not a quiet moment, not
// Escape.
//
// Which one to listen to is the owner's call. One that mirrors the text
// follows changes. One that acts on it (runs code, sends a message) follows
// submits, and its text is "unsaved" until one lands.

/** The quiet moment an editor waits before it sends a change, in ms. Long enough that a typist never triggers it. */
export const SAVE_DELAY = 800;
