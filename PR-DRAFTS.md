# Upstream pull request drafts

Local drafts for review; neither pull request has been submitted.

## phone-cli: attribute missing-reference diagnostics to the searched snapshot

This proposal keeps the searched snapshot sequence and element count together after cache invalidation and identifies the refreshed sequence separately. It corrects the diagnostic; it does not change reference validation or tap behavior.

In two stock captures, the message paired the new sequence with the old count (54); the attached refreshed tree had 87 nodes. Two patched captures paired each sequence with its own count (53 saved, 87 refreshed). All four rejected the deliberately nonexistent reference and left Display in front without dispatching a tap. The input was a controlled diagnostic, not a naturally occurring stale tap.

The patch includes a regression test. The offline replay checks recorded traces, not a live device. The captures are from one Samsung device; transient nodes differed between builds. See patches/phone-cli.patch and evidence/ for review. The test suite was not independently rerun in this editing session.

## Settings skill: document verify-only Samsung Display checks

This documentation-only proposal links a Samsung Display reference from the Settings skill. It describes how to verify motion smoothness, screen mode, dark-mode scheduling and screen timeout without changing the options.

The guide recommends a full snapshot, a fresh reference after scrolling, matching checked radios to their adjacent labels rather than reused IDs, separating schedule from current appearance, and confirming the Display page after Back. When the checked state or label relationship is unclear, it advises inspecting a screenshot or reporting uncertainty.

The guidance is based on a Samsung SM-A175F with Android 16 and Settings 16 in English. It is not a claim of coverage across Samsung models, releases or locales. See patches/Samsung-settings.patch and the case-study demonstration. No automated test is added by this documentation-only patch.
