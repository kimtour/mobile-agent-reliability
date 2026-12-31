# Mobile Agent Reliability Lab

An independent investigation of a misleading missing-reference diagnostic in phone-cli's Rust driver, using a physical Samsung device and recorded Android screen traces.

## The finding

The original error paired the saved screen's element count with a refreshed screen's sequence number. The Rust patch keeps the searched snapshot's count and sequence together and reports the current sequence separately. Tap validation is unchanged.

## Explore

- [Case study and 90-second demonstration](https://kimtour.github.io/mobile-agent-reliability/)
- [Rust driver patch](patches/phone-cli.patch) and [Samsung Settings guide patch](patches/Samsung-settings.patch)
- [Recorded trials](evidence/trials.csv) and stock/patched traces in `evidence/`
- [Offline trace auditor](replay.py) and [tests](tests/test_replay.py)

## Replay the evidence

Run python3 replay.py from this directory. The default audit compares two stock and two patched captures. Stock mismatches are expected; patched captures should be consistent. `--json` emits structured output; `--strict` exits nonzero if any capture is inconsistent. Individual capture directories can also be supplied as arguments.

Run the offline tests with `python3 -m unittest discover -s tests`. The tests run entirely on saved traces.

## Upstream review

- [Rust PR #82](https://github.com/lusor-ai/phone-cli/pull/82) passed Ubuntu and Windows CI. [Lusor queued it for internal adoption](https://github.com/lusor-ai/phone-cli/pull/82#issuecomment-8264013387). Release publication is pending.
- [Settings PR #263](https://github.com/lusor-ai/lusor/pull/263) includes four verified Samsung Display checks. Both scripted flows passed all four tasks on one device.
- [Review notes and timings](PR-DRAFTS.md) · [Technical article](ARTICLE.md) · [Third-party licensing](THIRD_PARTY_LICENSE.txt)
