# December 7 upstream reconciliation

> Historical snapshot. See the [December 14 reconciliation](2026-12-14-upstream-reconciliation.md) for the current stack.

The fork started at `9a7a6b2e23`, based on upstream `93dd2a4efb` (November 26). This update targets `7151a32843` (December 7). The recovery branch is `recovery/hermes-update-remote-pre-rebase-20261207-9a7a6b2e23`.

## Upstream scope

The update spans 6,658 commits, including 5,536 first-parent commits. Rename-aware comparison counts 9,837 files, 708,265 insertions and 211,263 deletions. A path-based breakdown counts 4,692 test and fixture files, 545 catalogue entries, 247 documentation files, 197 contributor or metadata files, 79 image or binary assets, four lockfiles and 4,073 remaining files including runtime, build and deployment changes.

The browser, approval and terminal implementations moved into top-level Python packages. SSH still uses the bundled transport. Sync retries retain acknowledged batches inside upstream's owning-profile scope. CDP launch, lease and approval queue changes follow their new modules. The memory notice contract overlaps upstream on reporting a failure and still adds clearing it on recovery. Upstream's Slack edit normalization is preserved in the early selection path. Catalogue updates for independently installed plugins have their own update policy.

## Retained patches

All 84 prior commits replayed in order with their original subjects and authors. Git paired 57 identically and 21 as revised. Six appeared as deletion/addition pairs after module moves. Those pairs retain the CDP endpoint lock, POSIX archive paths, Windows staging containment, representable archive names, acknowledged sync progress and guard path normalization. The previous stack adaptation is now `a14ae765bb`. The December integration commit `2169c65ced` adapts imports, tests and type contracts.

| Patch family | November 26 refs | December 7 refs |
|---|---|---|
| Portable file-only SSH uploads | `61675ee7d3` `926e4e0f00` `e76bfa487f` `a9d3850737` `dbf028b19d` | `a0b4646e4a` `6946a3adb3` `da6a0550cd` `8b8af46174` `aad38a4d8d` |
| On-demand configured CDP launch | `2add2812a9` `e07ef417d8` `420ab711f3` | `1961e7e0b4` `c1c51026cf` `ecabf6adf8` |
| TUI missing database handle recovery | `ebe698ade8` | `936ef17ae4` |
| External-CDP activity leases | `887e3dd12d` `f4dc930626` `7ccd880670` `43144f49e4` | `71014edc1a` `ddf28abdd9` `ca36711e26` `3a9cf2506b` |
| Canonical ancestry advisory | `88cda6ad59` | `b2f8f0af0a` |
| External-memory structured notice bridge | `1c07e75e75` `6b6f71f197` | `efcc502b82` `fc4e9a2ffd` |
| Doctor retirement documentation | `cda1010d26` | `02384dd753` |
| Hindsight checkout hygiene | `f1f3f7247d` `4406ec1a9f` | `d1f6697eda` `184d46d02c` |
| Implicit CLI memory workspace | `834d1e2a1f` | `aa55624994` |
| Exact approval public display context | `d922daaef9` | `2e7bc5d73e` |
| Linux ownership across clock steps | `8deef8a03f` | `0e0e78f14f` |
| Acknowledged SSH sync progress | `442acc335c` | `84b4ab7139` |
| ACP explicit editor close | `109ba6d8ab` | `ef18fba657` |
| Gated cron ghost-session lifecycle | `801daad799` | `ed48c8d0dc` |
| Mounted TUI conversation on reconnect | `f1c2059f38` | `dad9114243` |
| Profile-bound early Slack plugin selection | `821775720e` | `d50f1585ac` |
| SSH flaky-link resilience ([report](2026-11-18-ssh-flaky-link-resilience.md)) | `c668e62509` `6fc61ca90c` `19b7eb33e3` `89be970ef4` `1d566da6c3` `84825b3b47` `46a15d3e51` | `c3b9d0faba` `c25f5bd884` `9b472f989d` `b3a81e7562` `5ff2e4aefe` `9c7dafe3f6` `b43f80e43c` |
| SSH sync traffic ([report](2026-11-18-ssh-sync-traffic.md)) | `66c79e6b7c` `e0ea5b8fff` `5aec032318` `62b1db4d68` `3b7f58bcf0` `3f67a0ab52` `adb24e6132` | `e9d2074e91` `0f0d595cab` `2bcdbad61e` `7177340f71` `03e8bf83a4` `5bec6e9bc1` `a66e35f8e9` |
| Symlinked skill categories | `fbeab89842` | `964518912c` |

## Verification

The canonical runner passed 515 tests across 45 affected and adjacent files with 23 skips. The TUI passed 19 startup and reconnect tests, its typecheck, lint and build. All 24 repository checks passed against the target base.

On this WSL host, three committed prompt snapshot assertions also fail on unchanged upstream. Independent renders of the candidate and the upstream base produced byte-identical directories across all nine surfaces, including their tool definitions.
