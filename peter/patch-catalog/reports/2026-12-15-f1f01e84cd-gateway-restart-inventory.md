# Preserve gateway identity across manual stops

December 15, 2026 · `peter/hermes-patches` · source `f1f01e84cdb1bc2ec9d89e3c32c2c402d5f8959e` on `30734b9b1bcf9a66abb1a545ed71fc58c957d528`.

A custom macOS LaunchDaemon ran one multiplexed gateway. After an update the host inventory owed two successors for one historical PID. The plan named the profile, then the restart sweep recorded an anonymous stop. The startup warning persisted even after the profile returned on the expected SHA.

The local branch fast-forwarded to `a20e094d2441011378e12633c5f8eeffa9dd7c9d` after review. Carry both commits together. The second commit protects the boundary between checkouts. Together they change four production modules (+98/−27) and add one regression suite.

## What to preserve

- `hermes_cli/update_cmd_fleet.py` retains the profile when relaunch fails. If the PID file cannot identify the gateway, the control socket must identify that same PID. A supervisor wrapper cannot claim its child's identity.
- `hermes_cli/update_cmd_stale_survivors.py` carries the stale fleet row's profile through restart handling even when the runtime PID falls outside service discovery. Both paths reproduced the duplicate. The incident evidence cannot distinguish which ran.
- `hermes_cli/update_cmd_fleet_verify.py` records identified stops by profile and marks unresolved PID collisions explicitly. An earlier attempt's PID alone cannot identify a later stop. A `stopped_local` row requires a current gateway from this checkout covering the profile directly or through multiplexing. A foreign checkout can still cover its own untouched profiles.
- `hermes_cli/update_host_obligation.py` recognizes the legacy v1 ordered pair of a supervised gateway and its anonymous stop. The exception requires a different local PID serving that profile on current code with a changed SHA. V1 lacks process birth and attempt IDs. Ambiguous inventories keep the ordinary coverage checks.

No configuration or data migration is required. The patch leaves service discovery and signal delivery unchanged. Local source integration excludes publication, deployment and gateway restart. The actual macOS LaunchDaemon still needs a separately approved verification run.

## Initial candidate verification at `f1f01e84cd`

On Linux, four original regressions failed before the fix. All 18 cases in `tests/hermes_cli/test_update_gateway_stop_inventory.py` then passed. The focused `scripts/run_tests.sh` run passed 415 with 42 skipped and retries disabled. All 25 `scripts/check` checks passed.

The broader suites passed 2,088 tests on the candidate and 2,070 on the base, each with 95 skipped and one failure. Both failed the existing banner expectation in `test_update_channel_root_scope.py`.

## Integrated verification at `a20e094d24`

Independent review identified a case where another checkout serving the same profile cleared a local stop. The new regression failed on `f1f01e84cd` and passed with the local coverage check. The follow-up review found no blockers. All 25 `scripts/check --base 30734b9b1b` checks passed on the revised source.

The focused suite passed in both the candidate and the integrated Linux checkout using the PM test interpreter and isolated homes. Each run covered 40 files with 461 passes, including all 19 new cases, 42 skips and zero failures. The four modules also imported from the integrated checkout under its PM runtime interpreter.

```bash
scripts/run_tests.sh -j 5 --file-retries 0 tests/hermes_cli/test_update_{gateway_stop_inventory,external_checkout,scoped_reconciliation,fleet*,host_obligation,obligation_identity,receipt*,stale*,inventory,commit_obligations,pause_stop_evidence,launchd*,gateway_restart*}.py tests/hermes_cli/test_{restart_plan_reconciliation,gateway_restart_external_supervisor,fleet_matrix*}.py --tb=short
```

For a separately approved macOS check, resolve the service account's current interpreter from its install facts. Record the supervised PID and runtime PID independently. At the next approved update, compare the checkout SHA, runtime SHA, fleet rows and marker inventory. Confirm two ordinary CLI starts stay quiet after recovery. Keep the archived marker offline.

## Upstream overlap and retirement

The affected code matched upstream [d83985d182](https://github.com/NousResearch/hermes-agent/commit/d83985d182ee8bac472407d8047483bee48ee2c0). [#144754](https://github.com/NousResearch/hermes-agent/issues/144754) and [#147873](https://github.com/NousResearch/hermes-agent/issues/147873) describe the duplicate. [#105938](https://github.com/NousResearch/hermes-agent/issues/105938) covers the related wrapper and runtime PID split.

Rebase risk is high. [PR #147888](https://github.com/NousResearch/hermes-agent/pull/147888) matches stops by PID across inventory rows. [PR #169769](https://github.com/NousResearch/hermes-agent/pull/169769) also changes launchd handling and survivor classification. Drop the local patch once upstream passes the regression cases for both producers, legacy recovery, reused PIDs, foreign checkouts and independently owed gateways. Missing or stale replacements must still warn.
