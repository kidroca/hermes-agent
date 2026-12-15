# Hermes Agent local patch catalogue

## December 15 local addition — gateway restart inventory

The local `peter/hermes-patches` stack now has 20 families, including the 19 recorded on December 14.

| Source | Patch | Status |
|---|---|---|
| `f1f01e84cd` + `a20e094d24` | [Preserve gateway identity across manual stops](reports/2026-12-15-f1f01e84cd-gateway-restart-inventory.md) | Integrated locally. 461 tests passed, 42 skipped. High overlap with upstream PRs #147888 and #169769. macOS verification pending. |

## December 14 retained stack

The [December 14 reconciliation](reports/2026-12-14-upstream-reconciliation.md) maps the 19 families retained at that date to their source, tests and historical records. Earlier sections describe their dated snapshots.

## December 7 retained stack

The [December 7 reconciliation](reports/2026-12-07-upstream-reconciliation.md) lists all 19 retained patch families and their commits at that date.

## November 26 retained stack

The [November 26 reconciliation](reports/2026-11-26-upstream-reconciliation.md) records the previous refs.

## November 18 reviewed addition — locally integrated

This entry does not update or supersede the retained-stack receipt below.
Peter approved local integration after updating the Mac checkout to
`99a14664e4616abc88e66c01aa99477bb66f5a2d`. The two candidate commits were
fast-forwarded unchanged into `peter/hermes-patches`; no rebase was needed.
Fork push is reserved for Peter. No gateway restart or running-process activation is claimed.

| Date | Source ref | Title | Report | Status / upstream risk |
|---|---|---|---|---|
| 2026-11-18 | `98b0b285b1d10df6b1dc07ccf681963b1f7d1b0b` | Follow symlinked categories in skill-manager discovery | [Report](reports/2026-11-18-98b0b285b1-skill-manager-symlink-discovery.md) | Locally integrated; independent APPROVE (artifact read), fresh canonical 915 passed / 1 skipped; candidate 19 checks OK. High direct overlap #156015, medium shared-scanner overlap #143312; merge likelihood unknown. Push reserved for Peter; activation unverified. |

## November 15 update candidate — authoritative retained stack

Upstream `ce4de3cdc2a99276affd2ec12b3adde8f39636ab`; source snapshot
`80f822bf97e2021e15d5bd250eaa9e055812fe90`. This table and the
[November 15 reconciliation](reports/2026-11-15-upstream-reconciliation.md) supersede every active-stack claim below.
All subsequent sections and their original SHAs are historical receipts. No local
patch was dropped in this update. Publication and live activation are separate;
see the report for exact verification and publication status.

| Family | Previous refs → active refs | Decision |
|---|---|---|
| Portable file-only SSH uploads | `1555676d42` + `4fbb938355` + `029248e5e5` + `f536742a3e` + `fd80617053` → `acdb2b3e3b` + `f045e667b8` + `113e40dad4` + `40a814d7ff` + `43b68dd82a` | Retain |
| On-demand configured CDP launch | `bb1ab2ed2b` + `8b96c493a8` + `50e2d41660` → `3749b84b53` + `67eb1d7661` + `d52f4fa711` | Retain |
| TUI missing database handle recovery | `7eeca3e0ec` → `e20ebd57ff` | Retain |
| External-CDP activity leases | `c632658063` + `837340e9be` + `996bbd5d09` + `266cdb4f9e` → `fe809a042c` + `078fdce7ba` + `0ccb499852` + `ddabcdc8ef` | Adapt; preserve upstream scope/authorization |
| Canonical ancestry advisory | `ad345d8639` → `a9dda1b8ff` | Retain |
| External-memory structured notice bridge | `deec5144f1` + `f26abe24ec` → `a83f849157` + `fc22c3d4e5` | Retain |
| Doctor retirement documentation | `8318e5a98b` → `de330b0b18` | Retain |
| Hindsight checkout hygiene | `1d0b48f427` + `f07904a942` → `21b83877a5` + `7c232e9303` | Retain |
| Implicit CLI memory workspace | `680d8ffb8e` → `d6d1ec1717` | Retain |
| Exact approval public display context | `f62342fac0` → `9f3bed3977` | Adapt; preserve upstream scope/authorization |
| Linux ownership across clock steps | `0a6c1731b7` → `9e3b76c32e` | Retain |
| Acknowledged SSH sync progress | `f8c5506019` → `f6febd69a7` | Retain |
| ACP explicit editor close | `8c61935a29` → `68974a1d79` | Retain |
| Gated cron ghost-session lifecycle | `d3ef5ff94b` → `331a6741dc` | Retain |
| Mounted TUI conversation on reconnect | `3ca6298238` → `bee6161b04` | Retain |
| Profile-bound early Slack plugin selection | `9c43814849` → `db437d79b4` | Adapt; preserve upstream scope/authorization |
| SSH flaky-link resilience ([report](reports/2026-11-18-ssh-flaky-link-resilience.md)) | new → `a5777682e1` + `f083a4399f` + `bc98ceabd0` + `11ac86fe67` + `7eeaef18f8` + `4a98ab6650` + `e24a97a8cf` | Retain; local-only; watch upstream #62800 |
| SSH sync traffic ([report](reports/2026-11-18-ssh-sync-traffic.md)) | new → `cbaa49a50d` + `1618f6eb73` + `dca9c5dfaf` + `e41f74bc71` + `bd2fd93d6e` + `0bfecd9cab` + `32be5d0450` | Retain; local-only; rebase with the flaky-link family |

Every active ref above is listed in the [current report](reports/2026-11-15-upstream-reconciliation.md).

## Historical receipts — November 14 and earlier

## November 14 approved local integration — activation pending

Peter approved local fast-forward integration into `peter/hermes-patches`, including this catalogue update. Fork publication is reserved for Peter using `kidroca`. No gateway restart or plugin activation is included; source on disk is not evidence of a running gateway loading it.

| Date | Source ref | Title | Report | Status |
|---|---|---|---|---|
| 2026-11-14 | `9c438148494e6b73bbe8be5e1012938ebe8596df` | Profile-bound early Slack plugin selection | [Report](reports/2026-11-13-slack-early-selection.md) | Verified on exact `8bac3a7fde9378a009bc72c4a307b37c95f91fb4`: 648 scoped regression tests passed; additional 100-test run passed (includes 39 rerun hook cases); all 15 pinned checks, boundary lint and whitespace checks passed. Independent review found no confirmed defects. Offline addressed-follow-up probe confirmed identical thread session keys. Live delivery and consumer integration remain unverified; native authorization and strict-mention policy remain in force. |

## November 9 verified update

Authoritative retained stack for `update/hermes-patches-20261109` on upstream
`8ad89d45ac6a5da0c6b2cc641bcc12aa41ceb89b`. Source snapshot
`370cf2cc67a81270d7fed9bd4f90d96bbc7ea14c` passed the scoped verification and two
independent reviews. The live checkout remains at `59eb40fa8d`; fork publication
uses an explicit lease against that old tip. See the [November 9 reconciliation](reports/2026-11-09-upstream-reconciliation.md)
for the full lineage, conflict resolutions and verification limits.

| Date | Previous refs → active refs | Title | Report | Decision |
|---|---|---|---|---|
| 2026-11-09 | `ab77b1b0fe` + `6bef9fec10` + `625eedc9b1` + `872c5efd90` + `7ee1e480b7` → `1555676d42` + `4fbb938355` + `029248e5e5` + `f536742a3e` + `fd80617053` | Portable file-only SSH uploads | [Report](reports/2026-11-09-upstream-reconciliation.md) | Retain. |
| 2026-11-09 | `3debae964c` + `1155511c27` + `ada56f5856` → `bb1ab2ed2b` + `8b96c493a8` + `50e2d41660` | On-demand configured CDP launch | [Report](reports/2026-11-09-upstream-reconciliation.md) | Retain bounded launch and scoped endpoint locks. |
| 2026-11-09 | `0988d57974` → `7eeca3e0ec` | TUI missing database handle recovery | [Report](reports/2026-11-09-upstream-reconciliation.md) | Compose with upstream Daybreak sync. |
| 2026-11-09 | `559160ee29` + `1b64304918` + `838e2a0de8` + `f7044c220b` → `c632658063` + `837340e9be` + `996bbd5d09` + `266cdb4f9e` | External-CDP activity leases | [Report](reports/2026-11-09-upstream-reconciliation.md) | Retain around current browser route/daemon logic. |
| 2026-11-09 | `1ce79b79cb` → `ad345d8639` | Canonical ancestry advisory | [Report](reports/2026-11-09-upstream-reconciliation.md) | Retain separately from fork update selection. |
| 2026-11-09 | `b656e03cfb` + `3f31c1730d` → `deec5144f1` + `f26abe24ec` | External-memory structured notice bridge | [Report](reports/2026-11-09-upstream-reconciliation.md) | Adapt to upstream `agent_init_memory_provider.py`. |
| 2026-11-09 | `eb94493bc5` → `8318e5a98b` | Doctor retirement documentation | [Report](reports/2026-11-09-upstream-reconciliation.md) | Retain documentation only. |
| 2026-11-09 | `e6c99cea50` + `509b3ae339` → `1d0b48f427` + `f07904a942` | Hindsight checkout hygiene | [Report](reports/2026-11-09-upstream-reconciliation.md) | Personal routing remains ignored/untracked. |
| 2026-11-09 | `bd1700f5db` → `680d8ffb8e` | Implicit CLI memory workspace | [Report](reports/2026-11-09-upstream-reconciliation.md) | Move CLI-only fallback to upstream helper. |
| 2026-11-09 | `8ac370a23e` → `f62342fac0` | Exact approval public display context | [Report](reports/2026-11-09-upstream-reconciliation.md) | Partial retention; Discord retirement is upstream. |
| 2026-11-09 | `8be151aa45` → `0a6c1731b7` | Linux ownership across clock steps | [Report](reports/2026-11-09-upstream-reconciliation.md) | Retain; coordinated activation boundary unchanged. |
| 2026-11-09 | `b7bef45e35` → `f8c5506019` | Acknowledged SSH sync progress | [Report](reports/2026-11-09-upstream-reconciliation.md) | Retain retry checkpoints and upstream sync planning. |
| 2026-11-09 | `dd2f9a04c7` → `8c61935a29` | ACP explicit editor close | [Report](reports/2026-11-09-upstream-reconciliation.md) | Retain cancel/drain/detach with durable history. |
| 2026-11-09 | `40dcfd5a51` → `d3ef5ff94b` | Gated cron ghost-session lifecycle | [Report](reports/2026-11-09-upstream-reconciliation.md) | Retain; regression uses upstream `SessionActor`. |
| 2026-11-09 | `95a6b63c98` → `3ca6298238` | Mounted TUI conversation on reconnect | [Report](reports/2026-11-09-upstream-reconciliation.md) | Move transport fix to shared client; retain durable-ID recovery. |

Dropped as equivalent upstream behavior: `6ed0e4bbcd` (Discord exact-request
approval binding, upstream `cfed2ca71f`/`5ab58da1f6`) and `adbe42a737` (shared
satellite cron delivery, upstream `01dffd3b47`/`18e16bdd7d`). The mixed
`8ac370a23e` patch keeps public display context only; its local Discord retirement
implementation is superseded. No policy retirement is disguised as equivalence.

## Historical receipts — all subsequent sections

The following sections preserve their original dated SHAs and test/activation
claims. They are historical, including headings that originally said “active” or
“current”; use the November 9 table and report for the present candidate.

## November 2 integrated addition — TUI bundle rebuilt

Peter approved integration and rebuilding the live TUI bundle. The reviewed candidate
was fast-forwarded into `peter/hermes-patches`; newly opened TUIs load the rebuilt
bundle. Existing terminals retain their loaded version until reopened. No gateway
restart, fork push or upstream submission was performed.

| Date | Source ref | Title | Report | Status |
|---|---|---|---|---|
| 2026-11-02 | `95a6b63c98` | Preserve mounted TUI conversation across transport replacement | [Report](reports/2026-11-02-tui-reconnect-identity.md) | Integrated and TUI rebuilt; canonical 155 focused tests and typecheck passed. 11/12 canonical checks pass; unrelated ignored desktop archives trip the archive gate. Candidate full suite 1,898 passed / 2 skipped; independent review approved. Existing TUIs need reopening; no live interruption test or push. High overlap with open #114188. |

## October 30 integrated addition — activation pending

Canonical `peter/hermes-patches` fast-forwarded to `40dcfd5a51`; source is not
verified loaded (latest receipt: PID 3072054, code SHA `b6ffe5f6fc32`). Approved
external WSL restart is requested. Peter approved fork publication on October 30;
no upstream PR requested. Empty gate-fire rows
remain durable for dedup/audit but completed empty cron entries leave the picker.

| Date | Source ref | Title | Report | Status |
|---|---|---|---|---|
| 2026-10-30 | `40dcfd5a51` | Close gated cron fires without ghost picker sessions | [Report](reports/2026-10-30-cron-gate-ghost-sessions.md) | Integrated, activation pending; 6 RED regressions, canonical 77 tests / 12 checks passed; independent supplied-diff review: no blockers. Proven 635-row historical cleanup, zero deletes. High overlap with open unmerged #143808 / #145135 / #143562; reconcile when equivalent upstream is adopted. |

## October 27 active addition

Canonical `peter/hermes-patches` includes the reviewed source below. After Peter's
separate approval, gateway PID 375348 loaded `b7a5731dd2` on October 27; Discord
reconnected and lad-studio is served. No live canary or production-job rerun.

| Date | Source ref | Title | Report | Status |
|---|---|---|---|---|
| 2026-10-27 | `adbe42a737` | Shared cron delivery for satellites with local sessions | [Report](reports/2026-10-27-adbe42a737-satellite-cron-shared-delivery.md) | Integrated and loaded; 147 tests / 12 checks passed again in canonical checkout; independent exact-commit review: no blockers. Live delivery untested; no push/publication. Drop after equivalent upstream correction is adopted. |

## October 23 retained stack baseline

Baseline candidate `update/hermes-patches-20261023T185053Z` on upstream
`f3b5b980d6158794beb3d1044fd7b8ca4b8f0b23`; retained core patches are listed here,
with the October 27 addition above.
Published to the fork only by explicit lease from `b0f57c4e71`; live installation is a separate step. See the
[October 23 reconciliation](reports/2026-10-23-upstream-reconciliation.md) for lineage, decisions, verification and limitations.
All later sections are historical.

| Date | Patch ref | Title | Report | Recommendation |
|---|---|---|---|---|
| 2026-10-23 | `09569c8c85` + `a1203b14d2` + `73a84f541c` + `8560536e20` + `5bf03f258b` → `ab77b1b0fe` + `6bef9fec10` + `625eedc9b1` + `872c5efd90` + `7ee1e480b7` | Portable file-only SSH uploads | [Reconciliation](reports/2026-10-23-upstream-reconciliation.md) | Retained; `writelines` lint fix folded into the owner. |
| 2026-10-23 | `cb13b13673` + `dfe271189a` + `d5b03ba057` → `3debae964c` + `1155511c27` + `ada56f5856` | On-demand configured CDP launch | [Reconciliation](reports/2026-10-23-upstream-reconciliation.md) | Adapted onto `tools/browser_session_cdp.py` after upstream deleted `browser_tool_cdp.py`; env launch overrides retired (profile scope). |
| 2026-10-23 | `0b42ce86dd` → `0988d57974` | TUI missing session database handle recovery | [Reconciliation](reports/2026-10-23-upstream-reconciliation.md) | Retained; path still live under the unified runtime. |
| 2026-10-23 | `47b433357f` + `6fa1948ec7` + `13eda3a05e` + `19e407ef29` → `559160ee29` + `1b64304918` + `838e2a0de8` + `f7044c220b` | External-CDP activity leases | [Reconciliation](reports/2026-10-23-upstream-reconciliation.md) | Adapted: split carries upstream routing state; endpoint read is profile-scoped (`get_cdp_override_raw`). |
| 2026-10-23 | `bec721897b` → `1ce79b79cb` | Canonical ancestry advisory | [Reconciliation](reports/2026-10-23-upstream-reconciliation.md) | Retained unchanged. |
| 2026-10-23 | `8fa25cabad` + `c1d013b116` → `b656e03cfb` + `3f31c1730d` | Generic external-memory structured notice bridge | [Reconciliation](reports/2026-10-23-upstream-reconciliation.md) | Composed with upstream `initialize_for_agent`; extracted helpers equal upstream plus callbacks. |
| 2026-10-23 | `3ec89c64a8` → `eb94493bc5` | Doctor retirement docs | [Reconciliation](reports/2026-10-23-upstream-reconciliation.md) | Retained. |
| 2026-10-23 | `255404440a` + `94998ef764` → `e6c99cea50` + `509b3ae339` | Hindsight project bank identity and checkout hygiene | [Reconciliation](reports/2026-10-23-upstream-reconciliation.md) | Retained. |
| 2026-10-23 | `21fbc45964` + `977d4a420c` → `6ed0e4bbcd` + `8ac370a23e` | Discord exact-request approvals and settled-peer retirement | [Reconciliation](reports/2026-10-23-upstream-reconciliation.md) | Retained; upstream Discord still lacks request binding and retirement. |
| 2026-10-23 | `378d6c2106` → `bd1700f5db` | Implicit CLI workspace for memory providers | [Reconciliation](reports/2026-10-23-upstream-reconciliation.md) | Retained; gateway turns resolve the bound session cwd. |
| 2026-10-23 | `72cfc15381` → `8be151aa45` | Linux session ownership across clock steps | [Reconciliation](reports/2026-10-23-upstream-reconciliation.md) | Retained unchanged. |
| 2026-10-23 | `7afc5e3adb` → `b7bef45e35` | Acknowledged SSH sync progress | [Reconciliation](reports/2026-10-23-upstream-reconciliation.md) | Adapted: local batching/checkpoints kept, upstream `_plan_sync` content confirmation adopted. |
| 2026-10-23 | `3b3a308c24` + `9bfa349f24` + `fc63477679` + `91a85444cf` + `1a89ad0e21` + `d0b8381778` → `dd2f9a04c7` | ACP explicit close | [Reconciliation](reports/2026-10-23-upstream-reconciliation.md) | Old in-process family dropped (dead path under gateway ACP); replaced by gateway `session/close` detach. |

## Historical October 22 addition (now in the October 23 active table)

Source is integrated into `peter/hermes-patches`, not activated in existing processes.
Personal/local-only; no push or upstream publication requested. Frozen active table unchanged.

| Date | Patch ref | Title | Report | Upstream risk | Recommendation |
|---|---|---|---|---|---|
| 2026-10-22 | `7afc5e3adb6d357257ca1a1a95118986e01697e9` | Retain acknowledged SSH sync progress across retries | [Report](reports/2026-10-22-ssh-sync-progress.md) | High direct overlap with open #139385 (credited prior art); adjacent #131146/#96935; merge likelihood unknown | Integrated locally; 143 passed / 0 failed / 15 skipped across 12 files, final independent APPROVED. Parent macOS live upload/readback: 1,527 files, zero mismatches; predates final sync-back guard (4 RED→GREEN regressions). Preserve portable tar; in-memory call-level checkpoints only. Restart separately authorized; no push/publication. |

## Historical October 20 addition (now in the October 23 active table)

This addition is integrated into `peter/hermes-patches` and separately published as an upstream draft, not runtime-verified.
Activation requires separate authorization; the frozen active table is unchanged.

| Date | Patch ref | Title | Report | Upstream risk | Recommendation |
|---|---|---|---|---|---|
| 2026-10-20 | `72cfc15381ea7312142833263b97b7c521cfeb83` | Keep Linux session ownership stable across clock steps | [Report](reports/2026-10-20-72cfc15381-linux-session-identity.md) | High semantic overlap in identity hunks: #105714 / open conflicting #105720; inspiration, not cherry-pick | Integrated into `peter/hermes-patches`; separately published as draft [#141952](https://github.com/NousResearch/hermes-agent/pull/141952), upstream-based source `b86d013e8f` (120 tests / 11 files and 12 checks passed). Personal-stack receipt: 122 tests / 11 files, independent review APPROVE. Personal branch not pushed; restart/live acceptance pending. Not rolling-compatible; drain/stop/restart/reacquire together, never delete live leases. Drop only after equivalent upstream contract is verified. |

## Historical October 14 additions (now in the October 23 active table)

These entries are prepared for `peter/hermes-patches`; each row states its
integration/publication status. They are not claims of live deployment.
The frozen active-stack receipt below remains unchanged.

| Date | Patch ref | Title | Report | Upstream risk | Recommendation |
|---|---|---|---|---|---|
| 2026-10-15 | `977d4a420c44fb8bd97679c1004c769be93d9387` | Bind public approval context and retire exact Discord peers | [Report](reports/2026-10-15-977d4a4-attention-approval-context-settlement.md) | High runner/Discord ownership overlap #104960; adjacent hook identity #137574; historical merge likelihood unknown | Integrated locally on `peter/hermes-patches`; personal/local-only, no upstream PR or push intended. Fresh integrated checkout: 110 tests / 11 files PASS; prior source review APPROVE. Restart pending Peter; matching plugin/app not activated, live acceptance pending. No public-response patch (item 3). |
| 2026-10-14 | `21fbc45964` (original `2c44a104eb`) | Bind Discord approval buttons to exact queue requests | [Report](reports/2026-10-14-2c44a104eb-discord-exact-approval.md) | High exact overlap: #104960/#125039/#87554 remain open, unmerged and conflicting | Approved for publication; fresh 337 tests passed on Python 3.14.7 and independent review approved. Drop only after equivalent upstream behavior is proven; no live Discord validation claimed. |
| 2026-10-14 | `94998ef764` (corrects `255404440a`) | Keep personal Hindsight routing out of the shared tree | [Report](reports/2026-10-14-hindsight-checkout-hygiene.md) | Low; root ignore rule only, no provider source change | Preserve local configuration; ignore `/.hindsight/` and never rely on a tracked personal bank for worktree inheritance. |
| 2026-10-14 | `378d6c2106` | Pass implicit CLI workspaces to memory providers | [Report](reports/2026-10-14-378d6c2106-memory-cli-cwd.md) | High semantic init-helper overlap #105167; medium identity overlap #114452; complementary launch-cwd #136863 | Approved for integration/publication on `peter/hermes-patches`; 110 tests passed across 9 files and 5 settings-lookup smoke tests passed. Keep CLI-only fallback; live initialization/retention not claimed. |

## Historical October 9 active-table snapshot

Authoritative for frozen functional candidate `d0b8381778` on upstream
`8bff64d6ed3414a66976bfa8ab72c14b6bca2a6f`. Only this table has active core patch claims.
See the [October 9 reconciliation and verification receipt](reports/2026-10-09-upstream-reconciliation.md)
for exact retained lineage, independently reviewed corrective changes and limitations.
All later tables and prior receipts are historical, not replay instructions.

| Date | Patch ref | Title | Report | Recommendation |
|---|---|---|---|---|
| 2026-10-09 | `8a95378f3d` + `523ac0608f` + `1858f6ae23` + `8cd0a657b0` + `35a450380c` → `09569c8c85` + `a1203b14d2` + `73a84f541c` + `8560536e20` + `5bf03f258b` | Portable file-only SSH uploads | [Reconciliation](reports/2026-10-09-upstream-reconciliation.md) | Retain pre-write validation, NUL manifests, POSIX paths and Windows containment; preserve upstream optional no-sync construction. |
| 2026-10-09 | `8d53c1b168` + `6ae64b3b6f` + `d3b3f4b088` + `434eb6f3b8` + `6df3677cc3` → `3b3a308c24` + `9bfa349f24` + `fc63477679` + `91a85444cf` + `1a89ad0e21` + `d0b8381778` | ACP close, worker drain and runtime ownership | [Reconciliation](reports/2026-10-09-upstream-reconciliation.md) | Retain durable history and disconnect reopening; serialize close/load publication, interrupt detached children and carry process ownership across model replacement. |
| 2026-10-09 | `38eaa82cc4` → `bec721897b` | Canonical ancestry advisory | [Reconciliation](reports/2026-10-09-upstream-reconciliation.md) | Keep separate from fork update selection; upstream summary omits environment details, Source ancestry is in banner/full status. |
| 2026-10-09 | `27d84716a3` + `07c1171063` → `8fa25cabad` + `c1d013b116` | Generic external-memory structured notice bridge | [Reconciliation](reports/2026-10-09-upstream-reconciliation.md) | Retain optional callbacks only, preserve stock workspace semantics and mandatory egress scrubbing; extracted sibling helpers satisfy facade ratchets. |
| 2026-10-09 | `de0cffd125` + `57c5226407` + `5d83c0571a` → `cb13b13673` + `dfe271189a` + `d5b03ba057` | On-demand configured CDP launch | [Reconciliation](reports/2026-10-09-upstream-reconciliation.md) | Retain bounded launch and canonical endpoint locks; fixture signatures/status fields match upstream without weakening assertions. |
| 2026-10-09 | `68e5fe88ad` → `0b42ce86dd` | TUI missing session database handle recovery | [Reconciliation](reports/2026-10-09-upstream-reconciliation.md) | Preserve recovery after final synchronization, profile ownership and upstream admission/settlement ordering. |
| 2026-10-09 | `0849b72862` + `a108959e75` + `4cff3aaab5` + `0b1a7b5521` + `25b3bd0bd9` → `47b433357f` + `6fa1948ec7` + `13eda3a05e` + `19e407ef29` + `5e3107cbca` | External-CDP activity leases | [Reconciliation](reports/2026-10-09-upstream-reconciliation.md) | Keep cross-process activity/heartbeat/cleanup contracts; diagnostic logging remains optional fail-open, upstream harness cleanup stays intact. |
| 2026-10-09 | `e2768e778b` + `8bb68426c1` → `4d70117e69` + `3ec89c64a8` | Retained CDP docs and Doctor retirement correction | [Reconciliation](reports/2026-10-09-upstream-reconciliation.md) | Keep historical provenance; do not restore retired Doctor implementation, memory routing or recall/display policies. |

External Hindsight is separately versioned; this update does not modify its
repository, plugin source pin or live configuration. See the historical deployment receipt.

## Historical September 29 active-table snapshot

The former active section below is preserved verbatim as history; its claims of
current authority and keep recommendations no longer apply.

Authoritative for the candidate including the notice-only reduction following
`e89068fe4b` on upstream
`09581cacaa8db3b3241dbbabe76a351a2ce14f60`. Only this table has active core patch claims.
See the [September 29 reconciliation and verification receipt](reports/2026-09-29-upstream-reconciliation.md)
for exact lineage, intentional Doctor retirement and the separately versioned Hindsight port.
All later tables and prior receipts are historical.

| Date | Patch ref | Title | Report | Recommendation |
|---|---|---|---|---|
| 2026-09-29 | `8a95378f3d` + `523ac0608f` + `1858f6ae23` + `8cd0a657b0` + `35a450380c` | Portable file-only SSH uploads | [Reconciliation](reports/2026-09-29-upstream-reconciliation.md) | Retain pre-write validation, NUL file manifests, POSIX remote paths and Windows containment; adapt platform test marker only. |
| 2026-09-29 | `8d53c1b168` + `6ae64b3b6f` + `d3b3f4b088` + `434eb6f3b8` + `6df3677cc3` | ACP explicit close, worker drain and runtime retirement | [Reconciliation](reports/2026-09-29-upstream-reconciliation.md) | Retain close/history/drain contracts; compose upstream disconnect reopening with explicit-close boundaries. |
| 2026-09-29 | `38eaa82cc4` | Canonical ancestry advisory (separate from installable updates) | [Reconciliation](reports/2026-09-29-upstream-reconciliation.md) | Adapt obsolete checker into local-ref banner/status advisory; leave upstream update selection/cache ownership intact. |
| 2026-09-29 | `27d84716a3` (notice-only follow-up in this revision) | Generic external-memory structured notice bridge | [Reconciliation](reports/2026-09-29-upstream-reconciliation.md) | Retain only optional notice/clear callbacks for retention alerts. Routing uses stock scoped APIs without a core dependency; preserve upstream workspace semantics. |
| 2026-09-29 | `de0cffd125` + `57c5226407` + `5d83c0571a` | On-demand configured CDP launch | [Reconciliation](reports/2026-09-29-upstream-reconciliation.md) | Retain bounded launch, endpoint-scoped canonical locks and stale-discovery cleanup. |
| 2026-09-29 | `68e5fe88ad` | TUI missing session database handle recovery | [Reconciliation](reports/2026-09-29-upstream-reconciliation.md) | Retain DB recovery; do not restore historically retired preview/estimate policies. |
| 2026-09-29 | `0849b72862` + `a108959e75` + `4cff3aaab5` + `0b1a7b5521` + `25b3bd0bd9` | External-CDP activity leases (five formerly unpublished commits) | [Reconciliation](reports/2026-09-29-upstream-reconciliation.md) | Retain four implementation commits plus their catalogue commit; upstream harness import/preflight context adapted. |
| 2026-09-29 | `e2768e778b` + `8bb68426c1` | Retained CDP documentation and Doctor retirement correction | [Reconciliation](reports/2026-09-29-upstream-reconciliation.md) | Keep CDP documentation; remove obsolete deep-Doctor instructions. Doctor implementation family intentionally retired by Peter. |

The Hindsight-specific port is external, not a core ancestor: see the report for
`10c543b3a4d7cf020fd0efbf955f710dff101126`, deployment-preparation follow-up
`d13074c2` in `kidroca/hindsight` on `peter/hermes-hindsight`, and baseline/source
provenance. PR #4940 remains narrow and stock-compatible. No deployment or
publication is claimed here.

## Historical September 24 active-table snapshot

The former active section below is preserved verbatim as history; its claims of
current authority and keep recommendations no longer apply.

Authoritative for functional candidate `ed0a742fa9` on base `0592565e2b`.
Only this section has active patch claims. Every later table and prior report is
historical; preserved refs and recommendations are not instructions to replay them.

See the [final verification receipt](reports/2026-09-22-final-verification.md)
for bounded test results, independent review and deployment limitations.

| Date | Patch ref | Title | Branch | Report | Upstream risk | Recommendation |
|---|---|---|---|---|---|---|
| 2026-09-24 | `c57259c0e6` + `78b3c08653` + `3872af22de` + `ed0a742fa9` | Publish external-CDP browser activity leases | `peter/hermes-patches` | [Report](reports/2026-09-24-external-cdp-activity-leases.md) | Medium-high; several open browser lifecycle PRs overlap `tools/browser_use_cli.py`, but none exposes an external-CDP lease protocol | Keep until upstream provides equivalent cross-process activity signaling for operator-owned CDP browsers |
| 2026-09-22 | `0addfd7e7a` + `321c18132a` + `208e2fcbb8` + `cdb2dfb828` + `6b1b034810` + `d9353e5ea3` → `be991680f9` + `4af0015a74` + `9435889c90` + `9d8adff651` + `426c0f9258` | Portable file-only SSH uploads | `update/hermes-catalogue-20260922` | [Reconciliation](reports/2026-09-22-upstream-rebase.md) | Medium | Keep pre-write validation, literal NUL manifest outside staging, POSIX remote paths and Windows containment; prompt no-sync is not a local production delta |
| 2026-09-22 | `891b4f2e54` + `5fc24844ab` + `686c6074cb` + `0d6a498c7a` → `c0933dc147` + `ce7b571fe6` + `388e15403d` + `d9a8d7495b` | ACP close, owned worker drain and runtime retirement | `update/hermes-catalogue-20260922` | [Reconciliation](reports/2026-09-22-upstream-rebase.md) | High | Reuse upstream command_op and failed-model handling; final ref is regression coverage, not a second model_lock |
| 2026-09-22 | `63eb7278a0` + `6b291310b2` + `885c83175d` → `70b79d6498` + `727d0f8e92` + `ac070ab30e` | Safe bounded shallow/deep Doctor | `update/hermes-catalogue-20260922` | [Reconciliation](reports/2026-09-22-upstream-rebase.md) | Medium | Keep tracked read-only connections, snapshot checks, VM deadlines and interrupt propagation |
| 2026-09-22 | `6a45562236` → `dfbf559653` | Canonical-upstream fork status and banner | `update/hermes-catalogue-20260922` | [Reconciliation](reports/2026-09-22-upstream-rebase.md) | High | Keep canonical remote selection, exact counts and comparison-aware cache |
| 2026-09-22 | `920aa29273` → `b3551b9ce0` | Dynamic Hindsight project routing, missions and notices | `update/hermes-catalogue-20260922` | [Reconciliation](reports/2026-09-22-upstream-rebase.md) | High | Retain these contracts only; retired recall/display policy stays retired |
| 2026-09-22 | `5d97cd142a` + `104bb14617` + `dc35eb4155` → `054d15fd5c` + `c7e21c1950` + `1ec78b8d67` | On-demand configured CDP launch | `update/hermes-catalogue-20260922` | [Reconciliation](reports/2026-09-22-upstream-rebase.md) | Medium-high | Keep launch and endpoint-scoped locks; retirement deferred pending explicit deployment/config switch |
| 2026-09-22 | `5b7b5b2f23` (DB recovery portion only) → `43dcbf1513` | Recover missing TUI session DB handles | `update/hermes-catalogue-20260922` | [Reconciliation](reports/2026-09-22-upstream-rebase.md) | Medium | Preview portion dropped by choice; finite estimates are not a local production delta |
| 2026-09-22 | `feff9231e0` → `121fabf410` | Doctor and CDP launch documentation | `update/hermes-catalogue-20260922` | [Reconciliation](reports/2026-09-22-upstream-rebase.md) | Low | Keep synchronized with retained behavior |

## Historical September 17 active-table snapshot

All rows below are historical, including their former keep recommendations.

| Date | Patch ref | Title | Branch | Report | Upstream risk | Recommendation |
|---|---|---|---|---|---|---|
| 2026-09-17 | `0addfd7e7a` + `321c18132a` + `208e2fcbb8` + `cdb2dfb828` + `6b1b034810` + `d9353e5ea3` | Preserve portable file-only SSH uploads and skip prompt-probe sync | `peter/hermes-patches` | [Post-monster reduction](reports/2026-09-17-post-monster-reduction.md) | Medium; SSH archive and probe lifecycle remain active upstream surfaces | Keep pre-write validation, POSIX remote archive paths, Windows-safe staging, file-only portability, and no-sync probes together until upstream proves equivalent behavior |
| 2026-09-17 | `891b4f2e54` + `5fc24844ab` + `686c6074cb` + `0d6a498c7a` | Preserve explicit ACP session close, drain workers, and retire replaced runtimes safely | `peter/hermes-patches` | [Post-monster reduction](reports/2026-09-17-post-monster-reduction.md) | High; session lifecycle and worker ownership are concurrency-sensitive | Keep all four commits; review cancellation, drain, serialized replacement cleanup, preserved history, and reopen semantics together |
| 2026-09-17 | `03adb5863d` + `aa12a7891d` | Preserve fast startup and stable service probes | `peter/hermes-patches` | [Post-monster reduction](reports/2026-09-17-post-monster-reduction.md) | High overlap in CLI launch and systemd comparison paths; related upstream WSL PATH root-cause PR #73174 remains open | Keep while TUI launch still installs only when stale and WSL drive PATH entries remain volatile; never normalize drive-shaped mounts on native Linux |
| 2026-09-17 | `63eb7278a0` + `6b291310b2` + `885c83175d` | Add bounded deep database diagnostics | `peter/hermes-patches` | [Post-monster reduction](reports/2026-09-17-post-monster-reduction.md) | Medium; Doctor and state schema evolve frequently | Keep bounded shallow checks, snapshot-based explicit deep verification, SQLite VM deadlines, and interrupt propagation together |
| 2026-09-17 | `6a45562236` | Resolve fork status against canonical upstream | `peter/hermes-patches` | [Post-monster reduction](reports/2026-09-17-post-monster-reduction.md) | High exact-overlap potential in update discovery | Keep until canonical-remote selection and exact-count behavior are upstream |
| 2026-09-17 | `920aa29273` | Route project banks and retain notices reliably | `peter/hermes-patches` | [Post-monster reduction](reports/2026-09-17-post-monster-reduction.md) | High; Hindsight provider and async operation handling are active surfaces | Keep only project routing, mission sync, and retain-failure visibility; do not resurrect retired recall/display patches |
| 2026-09-17 | `5d97cd142a` + `104bb14617` + `dc35eb4155` | Launch configured CDP endpoints on demand | `peter/hermes-patches` | [Post-monster reduction](reports/2026-09-17-post-monster-reduction.md) | Medium-high; browser discovery and supervisor attachment overlap | Keep bounded first-use launch, alias compatibility, canonical endpoint-scoped serialization, and stale-discovery cleanup as one behavior |
| 2026-09-17 | `5b7b5b2f23` | Honor configured tool-preview budgets and recover TUI turns | `peter/hermes-patches` | [Post-monster reduction](reports/2026-09-17-post-monster-reduction.md) | High across gateway contracts, persistence, and frontend rendering | Keep end-to-end budget propagation, `0 = unlimited`, DB recovery, and finite fallback together |
| 2026-09-17 | `feff9231e0` | Document retained diagnostics and CDP launch behavior | `peter/hermes-patches` | [Post-monster reduction](reports/2026-09-17-post-monster-reduction.md) | Low | Keep synchronized with the active Doctor and browser patches |

## Legacy catalogue snapshot

| Date | Patch ref | Title | Branch | Report | Upstream risk | Recommendation |
|---|---|---|---|---|---|---|
| 2026-07-05 | `688174f58` | fix: preserve kanban completion artifacts | `peter/hermes-patches` | [Preserve Kanban completion artifacts](reports/2026-07-05-688174f58-kanban-completion-artifacts.md) | Superseded by upstream `e6c42b5d8` + `8030b01a2` | Dropped during the 2026-07-13 rebase; retain this report as historical context |
| 2026-07-05 | `06bd27472` → `2f22c5b31` → `3c7407e0d9` → `4bb58c22fc` → `70c7e3d7dd` → `7c849b8cbd` → `3db00f33be` → `9468f75521` → `861e01aa73` → `f7b9927213` (pre-2026-08-31 active) → `bee4d8d7a3` (pre-2026-09-05 active) → `b79c8b4678` | fix: disable kanban worker memory autoprefetch by default | `peter/hermes-patches` | [Disable Kanban worker memory autoprefetch](reports/2026-07-05-06bd27472-kanban-memory-autoprefetch.md) | Medium-high overlap with memory governance #45743 and worker env changes #55600 | Keep local patch; watch #45743/#55600 and port into upstream memory governance if it lands |
| 2026-07-05 | `de2392802`, `a45790619`, `6a726be99` → `e4eed0b1a` + `41be3faa9` + `ed0c4edc8` → `0c77b22982` + `42e16962a0` + `6fbd0ccd7a` → `b7edc3f88e` + `61dc02f515` + `99d093ca4a` → `e1f9e33e00` → `fdff3c5f95` → `edb594933a` + `95c3446380` → `4db2906daf` → `f4d5a6167c` + `9f75ed9a26` → `f292be73ea` → `f9981154c7` → `6db7a6f887` + `7b019f8643` + `cdec053d85` → `025484e4b6` + `bc989c2023` + `abf406a87b` → `6e5b507b06` + `d391adb58e` + `3c76a804d5` (pre-2026-08-31 active) → `a3f2575166` + `98351b44dc` + `30fbcd8ac3` (pre-2026-09-05 active) → `9ac81e8564` + `0a5e5a0f12` + `58b8111b42` | Browser/CDP launch overrides and approval UI preservation | `peter/hermes-patches` | [report](reports/2026-07-05-de2392802-browser-cdp-launch-overrides.md) | medium-high | Keep local patch and watch any upstream CDP/callback hardening work before rebasing; conflict risk is concentrated in browser_tool |
| 2026-07-05 | `474150a67` → `ed44e31a3` → `a547eaa832` → `3ae8460bb3` → `ed77ecde2a` → `9f42ba4db3` → `481b3f9502` → `9c038aeb26` → `d968b54e8c` → `f355d4aa81` (pre-2026-08-31 active) → `0026b24c3b` (pre-2026-09-05 active) → `9ea4812002` | Avoid SSH tar metadata failures during file sync | `peter/hermes-patches` | [report](reports/2026-07-05-474150a67-ssh-tar-metadata-sync.md) | low | Keep local patch; upstream overlap was not found |
| 2026-07-05 | `cb54764cb` → `64519d142`; transient rebase `3d85322ca` (historical) | Estimate TUI context usage without provider token counts | `peter/hermes-patches` | [report](reports/2026-07-05-cb54764cb-tui-context-estimate.md) | Retired in favor of upstream `83b7c52ec` unknown-state semantics | Dropped on 2026-07-27: the display-only rough estimate added conflict and plausible-looking precision without improving compression or context management; retain this report as historical context |
| 2026-07-05 | `199641e5f` → `bf46af1f5` → `9a2d0a41ca` → `300f2bb0f2` → `62c1295ccc` → `5d7c9902be` → `a97af5616a` → `87149f2c8a` → `b24faf6793` → `3711154f87` (pre-2026-08-31 active) → `7e88edde68` (historical) | Ring TUI bell on approval prompts | `peter/hermes-patches` | [report](reports/2026-07-05-199641e5f-tui-approval-bell.md) | Superseded by upstream `552159d222` + `632078bca7` | Dropped during the 2026-09-05 rebase; upstream now provides a configurable unified bell plus OSC 9/Warp notifications for interactive prompts |
| 2026-07-05 | `5b8b3423e` → `61945e806` → `c12201be16` → `ed69cf5942` → `39640471bb` → `6e19adaeef` → `ecb85ddccd` → `0eefbc09fd` → `13e8a3231b` → `78a6899c5a` (pre-2026-08-31 active) → `fe486c2ff7` (pre-2026-09-05 active) → `68da9c3d54` | Avoid unnecessary TUI npm install on launch | `peter/hermes-patches` | [report](reports/2026-07-05-5b8b3423e-tui-npm-install.md) | high | Very high overlap; expect upstream to change hermes_cli/main |
| 2026-07-05 | `c7bb02582`, `bd2740267` → `4e5278808` + `ec22e73cb` → `5e739d034e` + `0e7f68a806` → `21e6282757` + `ba0691c254` → `838f1de450` → `d5c283e08e` → `20888a2dca` + `c9cd4f9d6c` → `65a5866a82` → `c27bea8e6c` → `e542839ada` + `85da84a62b` → `2226c0e421` + `9a20db470a` → `bb126c27bf` + `43f436a45a` (pre-2026-08-31 active) → `b616ed07b5` + `946169ce3f` (pre-2026-09-05 active) → `0ef5268519` + `bf529bb485` | Recover and warn when TUI session DB is locked or unavailable | `peter/hermes-patches` | [report](reports/2026-07-05-c7bb02582-tui-session-db-recovery.md) | medium | Keep the local guard and warning |
| 2026-07-05 | `fa2eff205` → `8799ab6bf` → `b84e0d066e` → `d0b4dcbc9c` → `c8007de510` → `4aafc06193` → `f52f4728a2` → `18e8cd7cde` → `cafd6fa261` → `b6da3d1440` (pre-2026-08-31 active) → `269d04e78b` (pre-2026-09-05 active) → `b0e2810921` | Expose TUI memory recall context | `peter/hermes-patches` | [report](reports/2026-07-05-fa2eff205-tui-memory-recall-context.md) | medium-high | Medium-high conflict risk across agent turn finalization and TUI event types; preserve local debug visibility but reconcile with any upstream memory governance/display design |
| 2026-07-05 | `ef4fd42dc`, `8729cde09`, `04fa2c25a` → `ddd0f5e6f` + `9226a750d` + `42fca3fbf` → `a0006f51a2` + `983849d42c` + `01d82afd79` → `b7243c4db6` + `9fb637e06b` + `75377f5cfd` → `00ee62c47c` → `b6aef53af8` → `8cdb7c5093` + `3aa9c029b2` → `ec86ca14e2` → `575c368cd2` + `de31697c00` → `38e7ba34f3` → `02213d9f90` → `62995257ff` + `4b2130bb99` + `4c50954f21` → `e92cc75b71` + `6af863cff6` + `38b907ba6e` → `ce0b86e1ac` + `0aa9495f63` + `e1b51e5c1d` (pre-2026-08-31 active) → `add40eaaae` + `fc49f0989b` + `e6c4ab410a` (pre-2026-09-05 active) → `d6fa59f518` + `ef633c6406` + `459cdb72c4` | Label and bootstrap Hindsight recall context | `peter/hermes-patches` | [report](reports/2026-07-05-ef4fd42dc-hindsight-recall-format.md) | medium | Keep these small provider-local fixes; re-check plugins/memory/hindsight/__init__ |
| 2026-07-05 | `6e547a2c0` → `231f2eecd` → `6bfadc1e6c` → `dd5d9162c6` → `fdfae440b1` → `2537142766` → `82979d8a43` → `b66511c378` → `3cdb1516f7` → `e954cfe08e` (pre-2026-08-31 active) → `efece3df9c` (pre-2026-09-05 active) → `f305b88f10` | Show Slack memory context debug notices | `peter/hermes-patches` | [report](reports/2026-07-05-6e547a2c0-slack-memory-context-debug.md) | low-medium | Low-to-medium overlap found; keep local patch |
| 2026-07-05 | `365a63bfb` | Preserve Slack thread id in send_message | `peter/hermes-patches` | [report](reports/2026-07-05-365a63bfb-send-message-slack-thread.md) | Superseded by upstream adapter routing `93e25ceb13` + `d9fe008db` | Dropped during the 2026-07-25 rebase; retain this report as historical context |
| 2026-07-05 | `861dde520` | Dedupe Slack bang commands before slash rewrite | `peter/hermes-patches` | [report](reports/2026-07-05-861dde520-slack-bang-dedupe.md) | Superseded by upstream `5f3f1948b7` | Dropped during the 2026-07-25 rebase; retain this report as historical context |
| 2026-07-05 | `16b715b68` → `16838a406` → `1c8431de0a` → `8f6f1307cc` → `28e7566d64` → `fcd0d68195` → `b18959b360` → `1487c29ba9` → `2ae6acc361` → `f58dd2b5ce` (pre-2026-08-31 active) → `6fb9b776bd` (pre-2026-09-05 active) → `0a1fe9ad41` | Restore Kanban profile invocation guard | `peter/hermes-patches` | [report](reports/2026-07-05-16b715b68-kanban-profile-guard.md) | medium | Keep guard; watch upstream Kanban/runtime-profile work |
| 2026-07-13 | `95ae1dd56` → `1e6957b87` → `41292ec57` → `abd77244c` → `2e4fce9b45` + `5ab7c087f8` + `2dd15871f7` → `66215c0229` + `637e330a97` + `efc986feb3` → `e6fd3a7454` → `c382a829b4` → `2c83289366` + `16d7bfea0c` → `73a7d536c6` → `748a2768be` + `b257d30f89` → `41a5d072df` → `2257b85d8a` → `599014f6be` + `1746d6e99e` + `b19225e4a4` → `49416b4d32` + `0e9d09d21d` + `da5ea21f3a` → `25aad30dbd` + `4470bdd90c` + `fb3de4781a` (pre-2026-08-31 active) → `e189ce2bc9` + `ab2295dae4` + `3c3835b677` (pre-2026-09-05 active) → `f41c33abd2` + `735a2477b9` + `fe636b1e1e` | Surface failed Hindsight retention through the notice rail | `peter/hermes-patches` | [report](reports/2026-07-13-hindsight-retain-alerts.md) | high; adapted to upstream async operation tracking | Keep local; recovery requires synchronous success or every tracked async operation confirmed complete—not acceptance, failure, NotFound, transient status errors, or timeout |
| 2026-07-14 | `b0c1ab57c` → `814d405ab` → `ac4e5f5aa8` → `ca0179ec67` → `9546e51338` → `1ff1f90e59` → `98570a1f22` → `84cf96a4e6` → `44a15150d4` → `66a4249851` (pre-2026-08-31 active) → `6a513467f6` (pre-2026-09-05 active) → `dc7f9ad363` | Skip Hindsight automatic recall for short inputs | `peter/hermes-patches` | [report](reports/2026-07-14-b0c1ab57c-hindsight-short-auto-recall.md) | high | Keep local; reconcile with stale-prefetch lifecycle work #29865/#18372 and watch timeout PRs #43998/#42232 for mechanical conflicts |
| 2026-07-14 | `4ee8d0bfb` → `40b1bb407` → `cfd77f31bd` → `b49a3ecf1b` → `5e6f1ce42d` → `b9754b72ff` → `cd8ed73f71` → `235ffe34ba` → `b69b18b061` → `13087a3ba0` (pre-2026-08-31 active) → `f1a789855f` (pre-2026-09-05 active) → `87e639cfaf` | Sync configured Hindsight bank missions | `peter/hermes-patches` | [report](reports/2026-07-14-4ee8d0bfb-hindsight-bank-mission-sync.md) | high | Keep local; re-evaluate against exact-overlap #42320 and verify its demand-driven/nonblocking semantics before replacing this patch |
| 2026-07-15 | `78568898e` → `7b85e970e` → `f120632b37` → `dc959bb70f` → `8e7a126e4c` → `ddb78e01f9` → `af44c7fa21` → `4edc96188b` → `b7d23d5569` → `a34bde06de` (pre-2026-08-31 active) → `7f828a660b` (pre-2026-09-05 active) → `9fca4d7f0d` | Preserve Hindsight recall after short acknowledgements | `peter/hermes-patches` | [report](reports/2026-07-15-78568898e-hindsight-short-ack-recall.md) | high | Keep as the corrective successor to `b0c1ab57c`; preserve prior-turn completed/slow recall while gating only a newly started short-query recall, and reconcile with #29865/#18372 plus timeout PRs #43998/#42232 on rebase |
| 2026-07-15 | `b4697a1e0` → `a6f99a6b8` → `1369da7563` | Add current-turn Hindsight recall strategy (historical setting names) | `peter/hermes-patches` | [report](reports/2026-07-15-b4697a1e0-hindsight-current-wait-recall.md) | Superseded by upstream `34c727c5c2` current-turn `recall_sync` architecture | Dropped during the 2026-08-14 rebase; retain this report as historical context and do not restore the provider-local strategy |
| 2026-07-15 | `2145e9a9b` → `1ec1958a5` → `2f4203b7b8` | Clarify Hindsight recall query-timing settings | `peter/hermes-patches` | [report](reports/2026-07-15-2145e9a9b-hindsight-query-timing-settings.md) | Superseded by upstream `34c727c5c2`; provider-local timing names no longer match the upstream `recall_sync` architecture | Dropped during the 2026-08-14 rebase; retain this report as historical context and use the generic external-memory deadline for bounded latency |
| 2026-07-16 | `c9895f4cf` → `53a7b903a` → `b9b4f366b0` → `77ba2d467f` → `3edc972c42` → `0366d7db77` → `87864b8f27` → `fbb3040e10` → `b048210441` → `16fe841b03` (pre-2026-08-31 active) → `5af82e06e1` (pre-2026-09-05 active) → `18b520f233` | Support macOS BSD tar during SSH file sync | `peter/hermes-patches` | [report](reports/2026-07-16-macos-bsd-tar-sync.md) | very high exact overlap with open PR #26323 | Keep as a portability follow-up to `474150a67`/`23224f34a`; watch #26323 and replace only after equivalent file-only archive and directory-mode guarantees land upstream |
| 2026-07-18 | `e51bcd26c` → `a620386b2` → `989ac31b25` → `f6f5d4810d` → `1c078e3e06` → `cc336cac0b` → `81ba50b980` → `26f055d1d9` → `4a46b91b03` → `3d2ac62347` (pre-2026-08-31 active) → `82a5516588` (pre-2026-09-05 active) → `5688b53c4d` | Add recalled-memory provenance | `peter/hermes-patches` | [report](reports/2026-07-18-e51bcd26c-hindsight-recall-provenance.md) | very high overlap with open provenance PRs #60716/#31743; medium framing overlap #23933 | Keep this patch local; rebase/merge carefully to preserve safe optional-field fallback, string result contract, UTC timestamps, unified bracketed provenance when any data exists, compact session-suffix locator semantics, and material-conflict-only framing |
| 2026-07-18 | `e0284f334` → `f53b34553` → `3cf6f6d9c1` → `d7aa5bf32f` → `df8b8f22bf` → `57df878a9f` → `0967068348` → `50f0321b5c` → `2b26809fba` → `8c16fb3406` (pre-2026-08-31 active) → `0c2db8b397` (pre-2026-09-05 active) → `f0a7b34e30` | Preview explicit Hindsight retain content | `peter/hermes-patches` | [report](reports/2026-07-18-e0284f334-hindsight-retain-preview.md) | very high mechanical overlap with declarative-preview PR #28719/#28621; medium semantic privacy overlap #62344/#10661 | Keep local; if declarative previews land, port the retain mapping while preserving display-only forced secret redaction and no extra model/final-response duplication |
| 2026-07-18 | `6480450d1` → `51e2dcdbe` → `1c8dd46c4` → `4506407813` → `c32a7f34ad` → `97676b5ce6` → `b52daf74ee` → `02da8a6540` → `8bf529c9bb` → `fdf9a9a5ef` → `c07127db4e` (pre-2026-08-31 active) → `8b672eebe0` (pre-2026-09-05 active) → `c1af3ac41e` | Honor configured TUI tool preview length | `peter/hermes-patches` | [report](reports/2026-07-18-6480450d1-tui-tool-preview-length.md) | adapted 2026-07-27 to upstream `f0031abc3`/`cab6447d5` live/resumed raw-preview boundary; exact configurable-budget gap remains | Keep local until upstream covers session/profile scoping, both gateway surfaces, frontend rendering, hydration, positive budgets, and `0 = unlimited`; keep per-row expansion separate |
| 2026-07-19 | `578c68e6a` → `95b101e1c` → `59a62b3ba4` → `6e39c6976b` → `9d314cfedb` → `25a8368b62` → `66bd3cd05f` → `d4ab176e98` → `c2f13a1e49` → `03f4587d1a` (pre-2026-08-31 active) → `17930897d1` (pre-2026-09-05 active) → `477015f083` | Separate Slack Hindsight recall query context | `peter/hermes-patches` | [report](reports/2026-07-19-578c68e6a-slack-hindsight-recall-query.md) | very high mechanical overlap with Slack context/command PRs #66310/#66069; high semantic overlap with Hindsight prefetch PRs #29865/#18372 | Keep local; preserve authored-only continuation queries, current-first hydrated first-turn queries, enriched model/persistence payloads, and queued-event propagation when rebasing |
| 2026-07-23 | `f894287dd` → `93959cbbb` → `47f6724134` → `99df17b10b` → `f75cd7b58b` → `53bae59e4a` → `46ed95fd73` → `9265fa69b0` → `e5eed80373` → `0cf5bf7b90` (pre-2026-08-31 active) → `2fd50fa003` (pre-2026-09-05 active) → `3adee7b40d` | Honor per-platform Kanban tool opt-in | `peter/hermes-patches` | [report](reports/2026-07-23-f894287dd-kanban-platform-opt-in.md) | very high exact overlap with #64510/#64494; medium resolver conflict with #68047 | Keep local; watch #64510 and replace only after upstream preserves default-off behavior plus null-legacy, multi-platform, TUI, platform-isolation, and cache-isolation guarantees |
| 2026-07-25 | `3ddcb19a6` → `3369b6147` → `94bb2d8215` → `efc0fad22b` → `26e282bc8c` → `079a4c7da2` → `856adb686c` → `a7b734af6d` → `92092c5137` → `04fee974fd` (pre-2026-08-31 active) → `e72bb10508` (pre-2026-09-05 active) → `8dc731583e` | Bound Doctor state checks and harden FTS verification | `peter/hermes-patches` | [report](reports/2026-07-25-5c79641a3-doctor-state-checks.md) | Reconciled with schema-v23 FTS optimization `9acc4b47f` and WAL/runtime fixes `953cbc030`/`17bf3c828` | Keep only bounded shallow/default and snapshot-based deep Doctor behavior; use upstream repair, FTS schema, trigger, and WAL-runtime implementations |
| 2026-07-25 | `d7d72f7b7` → `acce69a54` → `524509a777` → `97a22e5917` → `7668e67efc` → `9ece37ed16` → `3cb83f7bd4` → `1107a74b70` → `2a5abdd187` → `9deb321ab9` (pre-2026-08-31 active) → `8a7749fb5f` (pre-2026-09-05 active) → `ba147e55e2` | Defer ACP session persistence until first prompt | `peter/hermes-patches` | [report](reports/2026-07-25-d7d72f7b7-acp-lazy-persistence.md) | Very high semantic overlap with open ghost-session issue #50799 | Keep until upstream applies first-real-activity persistence to ACP; drop independently when equivalent behavior and tests land |
| 2026-07-25 | `2408162d1` → `fbb0161d7` → `56d3069e66` → `447b24222a` → `00ff1ef18a` → `967949d357` → `a36e4cb3d8` → `d845568987` → `add38ca937` → `9244cb03b1` (pre-2026-08-31 active) → `3e6a5d66d3` (pre-2026-09-05 active) → `36486cbc96` | Close ACP sessions without deleting history | `peter/hermes-patches` | [report](reports/2026-07-25-2408162d1-acp-session-close.md) | Medium protocol overlap; no exact upstream ACP close implementation found | Keep until upstream guarantees cancel/drain, resource teardown, preserved history, bounded state, and compression-safe reopen semantics |
| 2026-07-27 | `6c4509399` → `0ee8c977f` → `035e797b0` → `b6d6f2e75` → `c4f46a0d9` → `d301755ee7` → `92eb8b0c4e` → `236873dac6` → `cadbdf51e8` → `8f6c8e9b21` → `0f8631adef` → `9b300aae68` → `9e191512ac` (pre-2026-08-31 active) → `090e902213` (pre-2026-09-05 active) → `9ece46cd35` | Ignore volatile WSL drive paths in systemd stale checks | `peter/hermes-patches` | [report](reports/2026-07-27-6c4509399-systemd-path-stale-check.md) | Very high exact overlap with open PR #62210; broader non-WSL symptom evidence in #46276 | Keep local; drop or reconcile only when upstream preserves meaningful non-drive PATH, arbitrary `/mnt`, combined-assignment, and non-PATH drift detection |
| 2026-07-30 | `0bdcb31e5` → `ac4996f6e` → `3e8ff12c34` → `e96e6fd77f` → `cde9f265d3` → `f5dab84ef2` → `6e83d5486b` → `2d093ee5fc` → `9826fd913f` → `452550c0c3` (pre-2026-08-31 active) → `f1f74a0fb1` (pre-2026-09-05 active) → `f68756293e` | Invalidate stale CDP discovery on browser cleanup | `peter/hermes-patches` | [report](reports/2026-07-30-0bdcb31e5-browser-cdp-cleanup-cache.md) | Low-medium; no matching upstream issue or PR found | Keep until upstream guarantees browser restarts cannot reuse cached process-specific CDP WebSocket UUIDs |
| 2026-07-30 | `034d505a4` → `630f674e1` → `02e84d55ad` → `87d27ae8a0` → `4a0ca5de69` → `a493780fe8` → `450d3e8e5e` → `3614a3dd45` → `b48ff745d3` → `4f8e38ca57` (pre-2026-08-31 active) → `500c865deb` (pre-2026-09-05 active) → `e6a631e54c` | Unify external-memory prefetch deadlines and queued recall queries | `peter/hermes-patches` | [report](reports/2026-07-30-034d505a4-memory-prefetch-deadlines.md) | High mechanical overlap in Hindsight and gateway queue paths; preserves upstream eight-second default | Keep until upstream provides an equivalent generic timeout config and queued-event recall-query propagation |
| 2026-07-31 | `52b50c157` → `652b895c7` → `e8071ce7e3` → `1a060e43b3` → `4d3a379f51` → `04866d35ac` → `6e61136e86` → `9630fd0c30` → `5f14096b69` → `c9bef5f5b4` (pre-2026-08-31 active) → `0080fdea6c` (pre-2026-09-05 active) → `20068b545f` | Serialize guarded curator skill reads | `peter/hermes-patches` | [report](reports/2026-07-31-52b50c157-curator-skill-view-serialization.md) | Very high semantic overlap with #73975/#73965; adapted to upstream reader/writer-aware batching | Keep temporarily; if #73975 merges and passes curator consolidation coverage, drop the local serialization patch |
| 2026-08-03 | `2a3814301` → `555d077a4` → `e506a696e3` → `e923efb3f6` → `c9519c86e3` → `0339000898` (historical) | Preserve provider retry output caps | `peter/hermes-patches` | [report](reports/2026-08-03-2a3814301-provider-retry-output-caps.md) | Retired after current-code audit found no profile consumer and a non-proving regression | Dropped during the 2026-08-23 rebase as unused/speculative metadata; profile extras can still overwrite the earlier ephemeral cap, but no bundled profile consumes the forwarded metadata and the local test did not exercise that ordering |
| 2026-08-04 | `7ab0293e4` → `dd42bea32f` → `d6271418fd` → `d352c1028b` → `cfcff7efb8` → `0a7cf47bc7` → `31c371f682` → `5329a73341` → `1e8f8e2e28` → `f5c0467155` → `1a37c28961` (pre-2026-08-31 active) → `f965496f8c` (pre-2026-09-05 active) → `1d9fe7129f` | Route Hindsight banks by Git project identity | `peter/hermes-patches` | [report](reports/2026-08-04-7ab0293e4-hindsight-git-project-routing.md) | Very high overlap with #62687; high mechanical overlap with #37563/#77554/#52987 | Keep local and watch #62687; drop only when upstream preserves Git-common identity, remote override/fallback, safe unresolved routing, and disabled auto recall |
| 2026-08-14 | `feb00ce956` → `b74ce0fb60` → `7dd4f18b73` → `0a47c05930` → `d853c44128` → `bf070c09f9` → `d5f8d59f47` → `825367ebfa` + `fad37e9536` (pre-2026-08-31 active) → `894a9ab51c` + `d644e77cec` (pre-2026-09-05 active) → `1338e943d5` + `4a71156e66` | Compare fork installs against canonical upstream | `peter/hermes-patches` | [report](reports/2026-08-14-fork-aware-upstream-status.md) | Very high exact overlap with #72789 and open PRs #38344/#63912/#72812 | Keep this narrow patch until upstream lands equivalent canonical-remote selection with exact-count, shallow/SSH, and cache semantics |
| 2026-09-06 | `2f826a2b1` | Skip SSH file sync for prompt metadata probes | `peter/hermes-patches` | [report](reports/2026-09-06-2f826a2b1-ssh-prompt-probe-sync.md) | Very high exact overlap with open PR #77933; adjacent lifecycle overlap with #72594/#77508 | Keep local until upstream lands an equivalent no-sync probe path; compare #77933's broader socket/cleanup semantics before dropping |

## Rebase history

- [2026-10-09: retain 34 patches, correct ACP resource handoffs and refresh to upstream `8bff64d6ed`](reports/2026-10-09-upstream-reconciliation.md)

- [2026-09-29: reconcile frozen candidate `8bb68426c1` on upstream `09581cacaa`](reports/2026-09-29-upstream-reconciliation.md)

- [2026-09-22: reconcile candidate `0769f3455b` on upstream `92dd332192`](reports/2026-09-22-upstream-rebase.md)

- [2026-09-17: rebuild a reduced local stack on post-monster upstream `691228447d`](reports/2026-09-17-post-monster-reduction.md)
- [2026-09-05: rebase the patch stack onto pre-monster upstream `63279301bc`, dropping the now-upstream TUI bell patch](reports/2026-09-05-pre-monster-upstream-rebase.md)
- [2026-08-31: rebase the 77-commit patch stack onto `upstream/main` at `38b7d0f4cf` and reconcile the active catalogue](reports/2026-08-31-upstream-rebase.md)
- [2026-08-27: rebase the 75-commit patch stack onto `upstream/main` at `ca753b96cb` and reconcile the active catalogue](reports/2026-08-27-upstream-rebase.md)
- [2026-08-23: rebase onto `upstream/main` at `b766607b5b`, drop unused provider-cap metadata, and reconcile the active catalogue](reports/2026-08-23-upstream-rebase.md)
- [2026-08-14: refresh the verified candidate onto `upstream/main` at `a90d5369f7`, integrate fork-aware status, and prepare guarded publication](reports/2026-08-14-publication-refresh.md)
- [2026-08-14: rebase the patch stack onto `upstream/main` at `c896c09c42`](reports/2026-08-14-upstream-rebase.md)
- [2026-08-09: rebase the 70-commit patch stack onto `upstream/main` at `2446c8bb67`](reports/2026-08-09-upstream-rebase.md)
