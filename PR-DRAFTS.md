# Upstream pull request drafts

Local drafts for review; neither pull request has been submitted.

## phone-cli: attribute missing-reference diagnostics to the searched snapshot

This change keeps the searched snapshot sequence and element count together after cache invalidation, and reports the refreshed sequence separately. It corrects diagnostic text without changing reference validation or tap behavior.

In two stock captures, the diagnostic paired sequence 2 with the saved snapshot's count of 54, while the refreshed tree contained 87 elements. In two patched captures, it reported saved sequence 1 and count 53, with current sequence 2; each refreshed tree contained 87. The invalid e999 reference was deliberately supplied as a controlled diagnostic, not a naturally occurring stale tap. The captures show Display remained in front; they do not establish whether a tap was dispatched.

The regression test exercises the missing-reference path and checks the searched sequence, count, current sequence and mock backend calls. Four offline Python replay tests passed locally. Claude's sandbox reported cargo fmt and driver/format test results for the earlier patch; the two added diagnostic assertions have not been rerun. Claude's sandbox also ran `cargo test -p phone-cli` on the earlier patch: 417 passed and one daemon shared-directory test failed. Cargo was unavailable locally. See patches/phone-cli.patch and evidence/.

AI assistance was used to draft and review this proposal.

## Settings skill: document verify-only Samsung Display checks

Target: lusor-ai/lusor, skills/settings. The distribution catalog's contribution guide directs app-skill changes to this source repository.

This documentation-only proposal links a Samsung Display reference from the Settings skill. It describes verify-only checks for motion smoothness, screen mode, dark-mode scheduling and screen timeout without changing the options.

The guide recommends a full snapshot, reacquiring rows after scrolling, associating checked radios with labels in the same option group, separating schedule from current appearance, and confirming the Display page after Back. When the checked state or label relationship is unclear, it advises inspecting a screenshot or reporting uncertainty.

The guidance is based on an observed Samsung SM-A175F with Android 16 and Settings 16 in English. It does not claim coverage across Samsung models, releases or locales. See patches/Samsung-settings.patch and the case-study demonstration. No automated device test was added.

AI assistance was used to draft and review this proposal.
