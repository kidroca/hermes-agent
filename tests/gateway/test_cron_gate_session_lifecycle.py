"""Stored picker visibility after cron finalizes a gated run."""
from types import SimpleNamespace


def test_stored_picker_omits_only_ended_empty_cron(tmp_path, monkeypatch):
    from gateway import session_listing
    from gateway.session_contract import SessionActor
    from persistence_assembly import open_persistence, profile_scope
    from persistence.conversation.sessions import NewSession
    from persistence.conversation.messages import NewMessage

    db = open_persistence(profile_scope(home=tmp_path), eager=True)
    for sid, source, ended, content in [
        ('skipped', 'cron', True, None), ('pending', 'cron', False, None),
        ('real', 'cron', True, 'real answer'), ('human', 'cli', True, None),
    ]:
        db.sessions.create(NewSession(sid, source))
        if content:
            db.messages.append(sid, NewMessage('assistant', content))
        if ended:
            db.sessions.end(sid, 'cron_suppressed')
    actor = SessionActor('owner', 'p', frozenset({'session:read', 'session:create'}), 'native')
    authority = SimpleNamespace(persistence=db, profile_id='p', _native_legacy_transports={'native': actor})
    monkeypatch.setattr(session_listing, '_closed_local_session',
                        lambda authority, actor, row, tip: {'id': row.session_id})
    try:
        rows = session_listing.stored_picker_sessions(authority, actor, limit=20)['sessions']
        assert {row['id'] for row in rows} == {'pending', 'real', 'human'}
    finally:
        db.close()
