# When a stale-screen error describes the wrong screen

A mobile agent needs an accurate account of the screen it searched. An error that mixes facts from two observations can send recovery in the wrong direction, even when the tool safely rejects the action.

## The mismatch

In a controlled test of phone-cli 0.7.6, a missing-reference error described snapshot 2 as containing 54 elements. The attached fresh tree had 87. The count of 54 belonged to the saved snapshot 1, not the refreshed snapshot 2.

In the Rust driver, resolve_ref saved the old sequence and element count, invalidated the cache, and read a fresh screen. The error combined the old count with the new sequence. The proposed patch keeps the searched sequence and count together and reports the current sequence separately.

## Testing the explanation

On a Samsung SM-A175F running Android 16 and Settings 16, two independent sessions navigated Screen mode and Back. One session then requested a deliberately nonexistent reference against its stored snapshot. This was a controlled diagnostic input, not a naturally occurring stale tap.

In two stock captures, the saved tree had 54 nodes and the fresh tree had 87; the error attributed 54 to the fresh sequence. In two patched captures, the saved tree had 53 nodes and the fresh tree had 87; the message attributed each count to the right sequence. Transient nodes differed between builds, so each message must be compared with its own trees.

All four runs rejected the invalid action and left the Display page in front. A regression test in the local patch checks the searched sequence, fresh tree, and absence of dispatched taps. The offline replay checks recorded traces; it is not a live device test.

## What this does and does not fix

This change corrects the explanation, not stale references themselves. It does not change tap validation or establish a general speed or accuracy improvement. The evidence is a small, single-device evaluation, and the patches remain local proposals with no upstream acceptance claimed.

The practical lesson is to preserve the identity of each observation alongside its facts. When a diagnostic reports both a searched snapshot and a refreshed one, naming both makes the evidence usable without pretending they are the same screen.

This is an independent, AI-assisted investigation. See docs/index.html for the case study and demonstration, patches/phone-cli.patch for the proposal, and evidence/ for the recorded trials.
