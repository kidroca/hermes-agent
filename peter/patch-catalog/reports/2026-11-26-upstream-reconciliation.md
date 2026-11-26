# November 26 upstream reconciliation

The fork and live checkout began at `f4a7446d2a`. Recovery ref `recovery/hermes-update-20261126-f4a7446` keeps that history. The upstream base advanced from `ce4de3cdc2` to `93dd2a4efb` across 3,908 commits and 5,956 files. The 82 replayed commits include the historical catalogue. Commit `03b2705c15` adapts the retained stack to the new interfaces.

## Cron sessions

Upstream PR #155300 closes runs that stop before agent construction and keeps the admission receipt and result. Peter confirmed that the picker was the problem. New early exits use upstream's `cron_suppressed` reason. The fork still omits ended cron lineages with zero messages on both the listed row and its tip. Pending cron sessions and conversations with messages remain visible. Historical rows require no edits.

## Other adaptations

The approval display reads task-bound context through upstream's helper and retrieves titles from the agent's owning store. TUI recovery now binds the recovered persistence handle on the final turn agent and preserves profile-specific ownership. ACP close and skill-manager discovery tests exercise the current interfaces. Browser lease and remote terminal guard replay differences are contextual. All input commits were accounted for, including the range-diff deletion/addition pair for the smaller cron picker patch.

## Active patches

| Patch family | Previous refs | Current refs | Decision |
|---|---|---|---|
| Portable file-only SSH uploads | `acdb2b3e3b` `f045e667b8` `113e40dad4` `40a814d7ff` `43b68dd82a` | `61675ee7d3` `926e4e0f00` `e76bfa487f` `a9d3850737` `dbf028b19d` | Retain |
| On-demand configured CDP launch | `3749b84b53` `67eb1d7661` `d52f4fa711` | `2add2812a9` `e07ef417d8` `420ab711f3` | Retain |
| TUI missing database handle recovery | `e20ebd57ff` | `ebe698ade8` | Retain with compatibility changes in `03b2705c15`. |
| External-CDP activity leases | `fe809a042c` `078fdce7ba` `0ccb499852` `ddabcdc8ef` | `887e3dd12d` `f4dc930626` `7ccd880670` `43144f49e4` | Retain |
| Canonical ancestry advisory | `a9dda1b8ff` | `88cda6ad59` | Retain |
| External-memory structured notice bridge | `a83f849157` `fc22c3d4e5` | `1c07e75e75` `6b6f71f197` | Retain |
| Doctor retirement documentation | `de330b0b18` | `cda1010d26` | Retain |
| Hindsight checkout hygiene | `21b83877a5` `7c232e9303` | `f1f3f7247d` `4406ec1a9f` | Retain |
| Implicit CLI memory workspace | `d6d1ec1717` | `834d1e2a1f` | Retain |
| Exact approval public display context | `9f3bed3977` | `d922daaef9` | Retain with compatibility changes in `03b2705c15`. |
| Linux ownership across clock steps | `9e3b76c32e` | `8deef8a03f` | Retain |
| Acknowledged SSH sync progress | `f6febd69a7` | `442acc335c` | Retain |
| ACP explicit editor close | `68974a1d79` | `109ba6d8ab` | Retain with compatibility changes in `03b2705c15`. |
| Gated cron ghost-session lifecycle | `331a6741dc` | `801daad799` | Keep picker filtering. Upstream owns session closure and records cron_suppressed. |
| Mounted TUI conversation on reconnect | `bee6161b04` | `f1c2059f38` | Retain |
| Profile-bound early Slack plugin selection | `db437d79b4` | `821775720e` | Retain |
| SSH flaky-link resilience ([report](2026-11-18-ssh-flaky-link-resilience.md)) | `a5777682e1` `f083a4399f` `bc98ceabd0` `11ac86fe67` `7eeaef18f8` `4a98ab6650` `e24a97a8cf` | `c668e62509` `6fc61ca90c` `19b7eb33e3` `89be970ef4` `1d566da6c3` `84825b3b47` `46a15d3e51` | Retain |
| SSH sync traffic ([report](2026-11-18-ssh-sync-traffic.md)) | `cbaa49a50d` `1618f6eb73` `dca9c5dfaf` `e41f74bc71` `bd2fd93d6e` `0bfecd9cab` `32be5d0450` | `66c79e6b7c` `e0ea5b8fff` `5aec032318` `62b1db4d68` `3b7f58bcf0` `3f67a0ab52` `adb24e6132` | Retain with compatibility changes in `03b2705c15`. |
| Symlinked skill categories | `98b0b285b1` | `fbeab89842` | Retain with compatibility changes in `03b2705c15`. |

## Verification

The canonical runner passed 508 tests across 41 files with 22 skips, including the real gateway cron suppression and picker regressions. The TUI passed 19 reconnect/startup tests, typechecking and its build. ESLint completed with warnings. All 22 repository checks passed. The separate prompt snapshot test fails on WSL on the unmodified upstream base as well. All nine rendered surfaces and their tool schemas matched byte for byte between upstream and the candidate.
