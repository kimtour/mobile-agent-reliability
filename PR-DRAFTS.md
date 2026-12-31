# Upstream contributions

## [Rust driver diagnostic, PR #82](https://github.com/lusor-ai/phone-cli/pull/82)

The driver now pairs the saved sequence with the saved element count and identifies the refreshed sequence separately. The fix changes the error message only. The regression test verifies the three diagnostic fields, the replacement screen and the mock backend's read-only calls.

[Ubuntu](https://github.com/lusor-ai/phone-cli/actions/runs/53026165227/job/164196560159) and [Windows](https://github.com/lusor-ai/phone-cli/actions/runs/53026165227/job/164196560654) passed on commit `7d2a474`. On December 31, 2026, [Lusor queued the fix for internal adoption](https://github.com/lusor-ai/phone-cli/pull/82#issuecomment-8264013387). Publication in a release is pending.

In two stock captures the diagnostic assigned 54 elements to snapshot 2, which contained 87. Snapshot 1 had 54. In two patched captures the saved tree had 53 elements and the refreshed tree had 87. Each error correctly paired 53 with snapshot 1 and reported current sequence 2. The controlled input was `e9999`. The captures establish which screen stayed in front. The mock test checks for tap dispatch separately.

## [Samsung Display guide, PR #263](https://github.com/lusor-ai/lusor/pull/263)

The Settings skill links to a guide for inspecting four Display options without changing them. [Lusor validated the verification records](https://github.com/lusor-ai/lusor/pull/263#issuecomment-8264099396) at `54fde0a`. Review is still open.

### Scripted verification on a physical Samsung SM-A175F

Android 16, Settings 16, English, phone-cli 0.7.6 over USB. Each cell reports calls and elapsed seconds. The baseline started with interactive snapshots and used full snapshots when necessary. The revised flow started with full snapshots.

| Observation | Baseline | Revised |
|---|---:|---:|
| High, configured 90 Hz | 6 / 6.397 | 7 / 7.147 |
| Vivid | 6 / 6.017 | 5 / 5.551 |
| Light, scheduling off | 5 / 5.297 | 5 / 5.214 |
| 2 minutes, viewing override on | 10 / 10.836 | 7 / 8.334 |

Both flows passed all four checks. An initial baseline motion attempt stopped on a stale reference after two calls and was excluded from the paired set. The paired runs included one stale retry each for revised motion and baseline timeout. Timeout starting trees differed. These timings include settling and retries, excluding setup and reset. This sample cannot establish a general speed advantage.

The [model trials](evidence/trials.csv) were a separate experiment. The paired checks above verified the revised navigation instructions.
