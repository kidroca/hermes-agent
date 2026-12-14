# December 14 upstream reconciliation

The fork started at `9b2d61057c` on upstream `7151a32843` (December 7). The new base is `a988e9639f` (December 14), 373 commits beyond v1.0.3. Recovery branch `recovery/hermes-update-remote-pre-rebase-20261214T091510Z` preserves the old fork.

## Upstream scope

The update spans 4,852 commits including 3,692 first-parent commits. Rename detection with a 5,000-file limit counted 6,688 changed files, 423,908 insertions and 103,976 deletions. A path-based breakdown counts 2,461 tests and fixtures, 844 documentation files, 353 catalogue records, 185 metadata and CI files, 87 asset and locale files, four lockfiles and 2,754 remaining files including runtime, build and deployment changes.

The documentation moved to Fumadocs. Built-in file tools moved into their own package. Neither move changes the fork's SSH transport. The lock changes include PyAV, the optional Vercel client and Hypothesis for tests. The Home Assistant and Claude subscription catalogue pins moved independently of installed plugin versions.

## Reconciliation

Of 86 original commits, 84 replayed with matching subjects and authors. Git paired 66 identically and 17 as revised. It displayed the ignore-only patch as a removal and addition. The previous persistence and package adaptations are now `cbea9e2e64` and `97610a0268`.

- Upstream `d2ecc0d4e7` sets the same SSH keepalive interval and count and tests them. This replaces `c3b9d0faba`.
- The original `d1f6697eda` added a local routing file that `184d46d02c` removed. Only the ignore rule is replayed as `6dc0c4c32d`. The new stack never tracks the file.
- Upstream `0daf2d22b6` and `97c810cf4f` handle linked skill discovery and editing. The fork retains five external-directory cases, including alias order, deletion limits and cycle handling. The fixture follows the cache change in `6dde8a83c8`.
- The SSH listing and retry tests now use the SyncEntry records introduced in `edc2a8b273`. Invalid mappings propagate a TypeError. Transfer failures still preserve acknowledged batches. Sync-back checks the upstream destination and skill-tree rules before applying the fork's confirmed-upload requirement.
- Slack resets the per-workspace bot identities on reconnect and keeps upstream's named client. Browser execution keeps the activity lease around upstream tab tracking. The moved gateway guide now points to the current approval module.

## Patch lineage

| Family | December 7 | December 14 |
|---|---|---|
| [Portable file-only SSH uploads](2026-07-05-474150a67-ssh-tar-metadata-sync.md) | `a0b4646e4a` `6946a3adb3` `da6a0550cd` `8b8af46174` `aad38a4d8d` | `5b699148fa` `dc53e3b268` `1e9663b325` `ac793d733f` `661397b277` |
| [On-demand configured CDP launch](2026-07-05-de2392802-browser-cdp-launch-overrides.md) | `1961e7e0b4` `c1c51026cf` `ecabf6adf8` | `ea79eb7693` `606253dea1` `56b947f86d` |
| [TUI missing database handle recovery](2026-07-05-c7bb02582-tui-session-db-recovery.md) | `936ef17ae4` | `83af312849` |
| [External-CDP activity leases](2026-09-24-external-cdp-activity-leases.md) | `71014edc1a` `ddf28abdd9` `ca36711e26` `3a9cf2506b` | `9010441da4` `e13edd1d3c` `d7299fe1b2` `ebae8bba1a` |
| [Canonical ancestry advisory](2026-08-14-fork-aware-upstream-status.md) | `b2f8f0af0a` | `1b75ebfd31` |
| [External-memory structured notice bridge](2026-09-29-upstream-reconciliation.md) | `efcc502b82` `fc4e9a2ffd` | `f90595da9b` `2a8b78a5af` |
| [Doctor retirement documentation](2026-07-25-5c79641a3-doctor-state-checks.md) | `02384dd753` | `4eaf73cd29` Historical retirement record only. |
| [Hindsight checkout hygiene](2026-10-14-hindsight-checkout-hygiene.md) | `d1f6697eda` `184d46d02c` | `6dc0c4c32d` Only the ignore rule remains. |
| [Implicit CLI memory workspace](2026-10-14-378d6c2106-memory-cli-cwd.md) | `aa55624994` | `069d6818d9` |
| [Exact approval public display context](2026-10-15-977d4a4-attention-approval-context-settlement.md) | `2e7bc5d73e` | `85e9216151` Only the public display context remains local. |
| [Linux ownership across clock steps](2026-10-20-72cfc15381-linux-session-identity.md) | `0e0e78f14f` | `8b18dccfeb` |
| [Acknowledged SSH sync progress](2026-10-22-ssh-sync-progress.md) | `84b4ab7139` | `67e8e353e8` |
| [ACP explicit editor close](2026-07-25-2408162d1-acp-session-close.md) | `ef18fba657` | `f4ab56873b` |
| [Gated cron ghost-session lifecycle](2026-10-30-cron-gate-ghost-sessions.md) | `ed48c8d0dc` | `f69421d82c` |
| [Mounted TUI conversation on reconnect](2026-11-02-tui-reconnect-identity.md) | `dad9114243` | `dcd5cb5b75` |
| [Profile-bound early Slack plugin selection](2026-11-13-slack-early-selection.md) | `d50f1585ac` | `b91ec03eff` |
| [SSH flaky-link resilience](2026-11-18-ssh-flaky-link-resilience.md) | `c3b9d0faba` `c25f5bd884` `9b472f989d` `b3a81e7562` `5ff2e4aefe` `9c7dafe3f6` `b43f80e43c` | `8f8f2016ab` `75739d1b9c` `9c9e72dd50` `654cba024a` `52929cf75a` `c495ecb03f` Upstream `d2ecc0d4e7` now supplies keepalives. |
| [SSH sync traffic](2026-11-18-ssh-sync-traffic.md) | `e9d2074e91` `0f0d595cab` `2bcdbad61e` `7177340f71` `03e8bf83a4` `5bec6e9bc1` `a66e35f8e9` | `0da564cc6a` `cee47ca78a` `24fd906d81` `e9fc630999` `c8bafe5491` `1dc96da18d` `57931b642b` |
| [Symlinked skill categories](2026-11-18-98b0b285b1-skill-manager-symlink-discovery.md) | `964518912c` | `eccff019c7` Tests only. Upstream `0daf2d22b6` supplies discovery. |

## Verification

The canonical runner passed 734 tests across 45 files with 23 skips. The TUI passed 19 startup and reconnect tests, type checking, lint and the build. All 25 repository checks passed against the new upstream base. These results cover the isolated source candidate. Live installation and doctor remain separate.
