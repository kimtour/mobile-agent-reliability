# Mobile Agent Reliability Lab

An independent, AI-assisted investigation of a misleading missing-reference diagnostic in phone-cli's Rust driver, using a physical Samsung device and recorded Android screen traces.

## The finding

The original error paired the saved screen's element count with a refreshed screen's sequence number. The local patch keeps the searched snapshot's count and sequence together and reports the current sequence separately. Tap validation is unchanged.

## Explore

- [Case study and 90-second demonstration](docs/index.html)
- [Rust driver patch](patches/phone-cli.patch) and [Samsung Settings guide patch](patches/Samsung-settings.patch)
- [Recorded trials](evidence/trials.csv) and stock/patched traces in `evidence/`
- [Offline trace auditor](replay.py) and [tests](tests/test_replay.py)

## Replay the evidence

Run python3 replay.py from this directory. The default audit compares two stock and two patched captures. Stock mismatches are expected; patched captures should be consistent. `--json` emits structured output; `--strict` exits nonzero if any capture is inconsistent. Individual capture directories can also be supplied as arguments.

Run the offline tests with `python3 -m unittest discover -s tests`. The prior Codex run reported four passing tests; this replay checks recorded traces, not live device behavior.

## Scope and status

The case study describes a small, single-device evaluation. It does not establish a general accuracy or speed improvement. Patches are locally tested proposals; no upstream acceptance or production deployment is claimed. See [third-party licensing](THIRD_PARTY_LICENSE.txt) before reuse. Review the traces and demonstration before any public release.

## Local drafts

- [Technical article](ARTICLE.md)
- [Pull request drafts](PR-DRAFTS.md)
