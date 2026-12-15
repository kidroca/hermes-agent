"""One external gateway must not owe two successors after an update (#144754, #147873)."""

from dataclasses import asdict
import os

import pytest

from hermes_cli import gateway, update_cmd, update_cmd_fleet as fleet, update_cmd_fleet_verify as verify
from hermes_cli import update_host_obligation as host, update_inventory, update_receipt

OLD, HEAD = "a" * 40, "b" * 40
GATEWAY = update_inventory.RuntimeRecord("gateway", "default", 455, "external", OLD, "0.21.7", "manual")
STOP = {"kind": "gateway", "profile": None, "pid": 455, "stopped_unmapped": True}
CURRENT = {"profile": "default", "pid": 27263, "state": "current", "code_sha": HEAD}


@pytest.fixture
def live(monkeypatch, tmp_path):
    monkeypatch.setattr(host, "host_obligation_path", lambda: tmp_path / "host-update-restart.json")
    monkeypatch.setattr(fleet, "_current_checkout_sha", lambda: HEAD)
    monkeypatch.setattr(update_cmd, "_current_checkout_sha", lambda: HEAD)
    rows = [CURRENT]
    monkeypatch.setattr(update_receipt, "collect_fleet_versions", lambda **kw: list(rows))
    return rows


@pytest.mark.parametrize("route", ["stale", "missing-pidfile", "failed-relaunch"])
def test_known_stop_owes_only_its_profile(route, live, monkeypatch, tmp_path):
    # The control socket identifies the runtime, while the custom job is outside service discovery.
    monkeypatch.setattr(gateway, "_get_service_pids", lambda **kw: set())
    monkeypatch.setattr(gateway, "find_profile_gateway_processes", lambda **kw: [])
    monkeypatch.setattr("gateway.control_socket.identify_gateway", lambda home: asdict(GATEWAY))
    plan = update_inventory.UpdatePlan()
    update_inventory._collect_gateway_runtimes(plan, [("default", tmp_path)], set())
    assert plan.runtimes == [GATEWAY]
    out = fleet._GatewayRestartOutcome(False, [], [455], [], [], [], [], set())
    stopped = []
    if route == "stale":
        live[:] = [dict(CURRENT, pid=455, state="stale", code_sha=OLD)]
        monkeypatch.setattr(fleet, "_drain_or_signal_gateway_for_update",
                            lambda pid, *a, **kw: stopped.append(pid) or True)
    else:
        live.clear()
        monkeypatch.setattr(gateway, "find_gateway_pids", lambda **kw: [455])
        monkeypatch.setattr("hermes_cli.update_fleet_scope.gateway_pid_home", lambda pid: str(tmp_path))
        monkeypatch.setattr("hermes_cli.update_fleet_scope.update_scope_homes", lambda: {tmp_path})
        monkeypatch.setattr("hermes_cli.update_fleet_scope.gateway_pid_foreign_checkout", lambda pid: None)
        if route == "failed-relaunch":
            monkeypatch.setattr(gateway, "find_profile_gateway_processes", lambda **kw: [GATEWAY])
            monkeypatch.setattr(gateway, "_prepare_profile_gateway_update_restart", lambda *a: None)
        monkeypatch.setattr(os, "kill", lambda pid, sig: stopped.append(pid))
        fleet._restart_manual_gateways(out, 1)

    monkeypatch.setattr(verify, "_print_legacy_units_warning", lambda: None)
    monkeypatch.setattr("hermes_cli.update_cmd_maint._refresh_dashboard_after_update", lambda **kw: None)
    monkeypatch.setattr(update_cmd, "_surviving_pre_update_serve_runtimes", lambda plan: [])
    monkeypatch.setattr(verify, "_collect_fleet_snapshot", lambda *a: list(live))
    fleet._write_fleet_restart_pending_marker(expected_sha=HEAD)
    verify._verify_fleet_after_update(out, _pre_update_plan=plan, _windows_gateway_resume=None, update_complete=False)
    assert stopped == [455]
    assert out.incomplete
    assert host.read_host_obligation()["inventory"]["runtimes"] == [dict(asdict(GATEWAY), stopped_local=True)]
    assert fleet._update_owes_fleet_restart(receipt={}, pending_manual=[])
    live[:] = [CURRENT]
    assert not fleet._update_owes_fleet_restart(receipt={}, pending_manual=[])


def test_legacy_external_stop_warning_tracks_live_successor(live, capsys):
    fleet._write_fleet_restart_pending_marker(expected_sha=HEAD, runtimes=[asdict(GATEWAY), STOP])
    for rows in ([], [dict(CURRENT, profile="other")], [dict(CURRENT, state="stale", code_sha=OLD)],
                 [dict(CURRENT, code_sha=OLD)], [dict(CURRENT, pid=455)],
                 [dict(CURRENT, state=update_receipt.EXTERNAL_STATE)]):
        live[:] = rows
        fleet._warn_pending_fleet_restart_on_startup()
        assert "did not restart" in capsys.readouterr().err
        assert fleet._fleet_restart_obligation_armed()
    live[:] = [CURRENT]
    fleet._warn_pending_fleet_restart_on_startup()
    assert "did not restart" not in capsys.readouterr().err
    assert not fleet._fleet_restart_obligation_armed()


@pytest.mark.parametrize("rows", [
    [asdict(GATEWAY), dict(STOP, pid=456)],
    [asdict(GATEWAY), STOP, dict(STOP, pid=456)],
    [asdict(GATEWAY), STOP, dict(asdict(GATEWAY), profile="other")],
    [asdict(GATEWAY), dict(STOP, start_time=123)],
    [dict(asdict(GATEWAY), start_time=123), STOP],
    [dict(asdict(GATEWAY), pid=0), dict(STOP, pid=0)],
    [dict(asdict(GATEWAY), code_sha="invalid"), STOP],
    [dict(asdict(GATEWAY), pid=True), dict(STOP, pid=1)],
    [dict(asdict(GATEWAY), profile="unknown"), STOP],
    [asdict(GATEWAY), dict(STOP, profile="other")],
    [asdict(GATEWAY), STOP, None],
])
def test_ambiguous_or_additional_stops_stay_owed(rows, live):
    fleet._write_fleet_restart_pending_marker(expected_sha=HEAD, runtimes=rows)
    assert fleet._update_owes_fleet_restart(receipt={}, pending_manual=[])
    assert fleet._fleet_restart_obligation_armed()


def test_same_sha_retry_cannot_borrow_a_previous_runs_pid(live):
    fleet._write_fleet_restart_pending_marker(expected_sha=HEAD, runtimes=[asdict(GATEWAY)])
    verify._record_owed_gateway_inventory(update_inventory.UpdatePlan(), [455])
    assert fleet._update_owes_fleet_restart(receipt={}, pending_manual=[])
    live.append(dict(CURRENT, profile="other", pid=27264))
    assert not fleet._update_owes_fleet_restart(receipt={}, pending_manual=[])


def test_second_profile_discovered_at_stop_is_independently_owed(live):
    plan = update_inventory.UpdatePlan(runtimes=[GATEWAY])
    fleet._write_fleet_restart_pending_marker(expected_sha=HEAD)
    verify._record_owed_gateway_inventory(plan, stopped_profiles={455: "default", 456: "work"})
    assert fleet._update_owes_fleet_restart(receipt={}, pending_manual=[])
    live.append(dict(CURRENT, profile="unrelated", pid=27264))
    assert fleet._update_owes_fleet_restart(receipt={}, pending_manual=[])
    live.append(dict(CURRENT, profile="work", pid=27265))
    assert not fleet._update_owes_fleet_restart(receipt={}, pending_manual=[])


def test_single_named_gateway_needs_no_extra_successor(live):
    fleet._write_fleet_restart_pending_marker(expected_sha=HEAD, runtimes=[asdict(GATEWAY)])
    assert not fleet._update_owes_fleet_restart(receipt={}, pending_manual=[])


def test_foreign_checkout_cannot_replace_a_gateway_stopped_here(live):
    plan = update_inventory.UpdatePlan(runtimes=[GATEWAY])
    fleet._write_fleet_restart_pending_marker(expected_sha=HEAD, runtimes=[asdict(GATEWAY)])
    verify._record_owed_gateway_inventory(plan, stopped_profiles={455: "default"})
    live[:] = [dict(CURRENT, state=update_receipt.EXTERNAL_STATE, code_sha=OLD),
               dict(CURRENT, profile="other", pid=27264)]
    assert fleet._update_owes_fleet_restart(receipt={}, pending_manual=[])
    live[1] = dict(live[1], served_profiles=["default", "other"])
    assert not fleet._update_owes_fleet_restart(receipt={}, pending_manual=[])
