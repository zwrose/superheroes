"""#2679: the start hook rewrites the lines it owns in `CLAUDE_ENV_FILE` instead of appending them.

After any number of starts the file holds one record per hook-owned name, carrying the newest
value, and every byte the hook did not write is kept unchanged and in order.
"""
import builtins
import hashlib
import importlib.util
import io
import json
import os
import shlex
import stat
import subprocess
import sys
import tempfile

import pytest

_PLUGIN = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_HOOK_PATH = os.path.join(_PLUGIN, "hooks", "session_start.py")
_LIB = os.path.join(_PLUGIN, "lib")
sys.path.insert(0, _LIB)

import cloud_pass  # noqa: E402
import host_model  # noqa: E402

HOST = host_model.HOST_MODEL_ENV
TRANSCRIPT = host_model.TRANSCRIPT_ENV
FROM = host_model.TRANSCRIPT_FROM_ENV
PASS = cloud_pass.PASS_ENV
MARKER = cloud_pass.PASS_MARKER_ENV
COPY = cloud_pass.START_COPY_ENV
# the five names one cloud start with no pass writes
FIVE = (HOST, TRANSCRIPT, FROM, PASS, COPY)
SESSION = "session-2679"
MODEL = "claude-opus-5"


@pytest.fixture(autouse=True)
def _isolate(tmp_path, monkeypatch):
    """The hook runs the real reaper and reads the reviewer sign-in: never the owner's."""
    home = tmp_path / "isolated-home"
    home.mkdir()
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "isolated-config"))
    for name in ("CODEX_HOME", "CLAUDE_CODE_REMOTE", "SUPERHEROES_REVIEWER_PASS", "CLAUDE_ENV_FILE"):
        monkeypatch.delenv(name, raising=False)


def _load_hook(module_name="session_start_env_file_2679"):
    spec = importlib.util.spec_from_file_location(module_name, _HOOK_PATH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _stdin(monkeypatch, payload):
    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps(payload)))


def _payload(tmp_path, transcript):
    return {"source": "startup", "cwd": str(tmp_path), "session_id": SESSION, "model": MODEL,
            "transcript_path": str(transcript)}


def _start(mod, monkeypatch, payload, recorder=False):
    """One `main()` of the loaded hook; with `recorder` a fresh start-copy recorder, as a cloud
    script start installs, so the start copy is written too."""
    if recorder:
        mod._RECORDER = {"roots": [], "parts": {}, "stopped": False}
    _stdin(monkeypatch, payload)
    assert mod.main() == 0


def _lines(path):
    return path.read_bytes().decode("utf-8", errors="surrogateescape").split("\n")


def _records(lines, name):
    """The lines that begin a record of `name`: `export NAME=...` or the exact `unset NAME`."""
    return [ln for ln in lines if ln.startswith("export %s=" % name) or ln == "unset %s" % name]


def _export(name, value):
    return "export %s=%s" % (name, shlex.quote(value))


def _sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _sourced(env_file, name):
    done = subprocess.run(
        ["/bin/sh", "-c", '. %s; printf %%s "$%s"' % (shlex.quote(str(env_file)), name)],
        capture_output=True, text=True, timeout=60, env={"PATH": os.environ.get("PATH", "")})
    assert done.returncode == 0, done.stderr
    return done.stdout


def _blocked(unsets=(), kept=(), exports=()):
    """The text the hook writes: its unset block, the kept lines, its export block (each block
    only when it holds a record), with the hook's own marker lines."""
    hook = _load_hook("session_start_env_file_2679_markers")
    begin_u, end_u = (m.decode() for m in hook._UNSET_BLOCK)
    begin_e, end_e = (m.decode() for m in hook._EXPORT_BLOCK)
    out = "".join(ln + "\n" for ln in ([begin_u, *unsets, end_u] if unsets else []))
    out += "".join(ln + "\n" for ln in kept)
    return out + "".join(ln + "\n" for ln in ([begin_e, *exports, end_e] if exports else []))


def _no_tmp(folder):
    return [p.name for p in folder.iterdir() if p.name.endswith(".tmp")] == []


@pytest.fixture
def cloud_mod(monkeypatch):
    """A loaded hook in a cloud session (so the unset is written) that holds no pass."""
    monkeypatch.setenv("CLAUDE_CODE_REMOTE", "true")
    return _load_hook()


# --- 1. bounded after 200 starts (all three writers) ----------------------------------------

def test_the_file_stays_one_start_long_after_200_starts(tmp_path, monkeypatch, cloud_mod):
    env_file = tmp_path / "env.sh"
    transcript = tmp_path / "transcript.jsonl"
    transcript.write_text('{"a":1}\n', encoding="utf-8")
    monkeypatch.setenv("CLAUDE_ENV_FILE", str(env_file))
    payload = _payload(tmp_path, transcript)

    _start(cloud_mod, monkeypatch, payload, recorder=True)
    one_start = env_file.read_bytes()
    for _ in range(199):
        _start(cloud_mod, monkeypatch, payload, recorder=True)

    final = env_file.read_bytes()
    assert len(final) == len(one_start)
    lines = _lines(env_file)
    expected = {HOST: _export(HOST, MODEL), TRANSCRIPT: _export(TRANSCRIPT, str(transcript)),
                FROM: _export(FROM, str(transcript.stat().st_size)), PASS: "unset %s" % PASS}
    for name, line in expected.items():
        assert _records(lines, name) == [line], name
    copies = _records(lines, COPY)
    assert len(copies) == 1
    record = json.loads(shlex.split(copies[0][len("export %s=" % COPY):])[0])
    assert record["session"] == SESSION
    assert _records(lines, MARKER) == []


# --- 2. a changed value ----------------------------------------------------------------------

def test_a_changed_transcript_path_leaves_only_the_newest(tmp_path, monkeypatch):
    env_file = tmp_path / "env.sh"
    monkeypatch.setenv("CLAUDE_ENV_FILE", str(env_file))
    first, second = tmp_path / "first.jsonl", tmp_path / "second.jsonl"
    mod = _load_hook()
    _start(mod, monkeypatch, _payload(tmp_path, first))
    _start(mod, monkeypatch, _payload(tmp_path, second))
    lines = _lines(env_file)
    assert _records(lines, TRANSCRIPT) == [_export(TRANSCRIPT, str(second))]
    assert str(first) not in env_file.read_text(encoding="utf-8")


# --- 3. foreign lines survive ----------------------------------------------------------------

def test_foreign_lines_survive_byte_for_byte_and_in_order(tmp_path, monkeypatch):
    env_file = tmp_path / "env.sh"
    foreign = ["export OTHER=1", "# note", "alias x=y", "export TAIL='a b'"]
    seed = [foreign[0], _export(HOST, "old"), foreign[1], _export(TRANSCRIPT, "/old/t.jsonl"),
            foreign[2], "unset %s" % PASS, _export(FROM, "7"), foreign[3]]
    env_file.write_text("\n".join(seed) + "\n", encoding="utf-8")
    monkeypatch.setenv("CLAUDE_ENV_FILE", str(env_file))
    _start(_load_hook(), monkeypatch, _payload(tmp_path, tmp_path / "t.jsonl"))
    lines = _lines(env_file)
    assert [ln for ln in lines if ln in foreign] == foreign
    assert env_file.read_text(encoding="utf-8") == _blocked(
        ["unset %s" % PASS], foreign,
        [_export(HOST, MODEL), _export(TRANSCRIPT, str(tmp_path / "t.jsonl")), _export(FROM, "0")])
    assert _records(lines, HOST) == [_export(HOST, MODEL)]
    # the pass line is not written by a start outside a cloud session, so its last copy stays
    assert _records(lines, PASS) == ["unset %s" % PASS]


# --- 4 and 6. a pre-grown file shrinks to one record per name; the result sources ------------

def _block(i):
    copy = json.dumps({"schema": 1, "session": "old-%d" % i}, sort_keys=True, separators=(",", ":"))
    return [_export(HOST, "model-%d" % i), _export(TRANSCRIPT, "/old/%d.jsonl" % i),
            _export(FROM, str(i)), "unset %s" % PASS, _export(MARKER, _sha("pass-%d" % i)),
            _export(COPY, copy)]


def _grown_start(tmp_path, monkeypatch, cloud_mod):
    env_file = tmp_path / "env.sh"
    seed = [line for i in range(300) for line in _block(i)]
    env_file.write_text("\n".join(seed) + "\n", encoding="utf-8")
    assert env_file.stat().st_size > 30000
    monkeypatch.setenv("CLAUDE_ENV_FILE", str(env_file))
    # keep the start copy independent of whatever other tests have imported from the plugin
    monkeypatch.setattr(cloud_mod, "_unattributed", lambda *args: [])
    transcript = tmp_path / "transcript.jsonl"
    transcript.write_text("{}\n", encoding="utf-8")
    _start(cloud_mod, monkeypatch, _payload(tmp_path, transcript), recorder=True)
    return env_file, transcript


def test_300_pre_grown_blocks_shrink_to_one_record_per_name(tmp_path, monkeypatch, cloud_mod):
    env_file, transcript = _grown_start(tmp_path, monkeypatch, cloud_mod)
    assert env_file.stat().st_size < 2048
    lines = _lines(env_file)
    assert _records(lines, HOST) == [_export(HOST, MODEL)]
    assert _records(lines, TRANSCRIPT) == [_export(TRANSCRIPT, str(transcript))]
    assert _records(lines, FROM) == [_export(FROM, str(transcript.stat().st_size))]
    assert _records(lines, PASS) == ["unset %s" % PASS]
    copies = _records(lines, COPY)
    assert len(copies) == 1
    assert json.loads(shlex.split(copies[0][len("export %s=" % COPY):])[0])["session"] == SESSION
    # this start places no pass, so it does not write the marker: the last block's copy stays
    assert _records(lines, MARKER) == [_export(MARKER, _sha("pass-299"))]


def test_the_shrunk_file_sources_to_the_newest_values(tmp_path, monkeypatch, cloud_mod):
    env_file, transcript = _grown_start(tmp_path, monkeypatch, cloud_mod)
    assert _sourced(env_file, HOST) == MODEL
    assert _sourced(env_file, TRANSCRIPT) == str(transcript)
    assert _sourced(env_file, MARKER) == _sha("pass-299")


# --- 5. a name this start does not write keeps its last value --------------------------------

@pytest.mark.parametrize("remote", [False, True])
def test_a_marker_not_written_this_start_keeps_only_its_newest(tmp_path, monkeypatch, remote):
    env_file = tmp_path / "env.sh"
    older, newer = _export(MARKER, _sha("older")), _export(MARKER, _sha("newer"))
    env_file.write_text("%s\n# between\n%s\n" % (older, newer), encoding="utf-8")
    monkeypatch.setenv("CLAUDE_ENV_FILE", str(env_file))
    if remote:
        monkeypatch.setenv("CLAUDE_CODE_REMOTE", "true")
    _start(_load_hook(), monkeypatch, _payload(tmp_path, tmp_path / "t.jsonl"))
    lines = _lines(env_file)
    assert _records(lines, MARKER) == [newer]
    assert "# between" in lines


# --- 7. failure paths raise nothing, keep the old bytes, leave no temp file ------------------

def _raiser(exc):
    def raise_it(*args, **kwargs):
        raise exc
    return raise_it


def _break_open(monkeypatch, target):
    real_open = builtins.open

    def fake_open(file, mode="r", *args, **kwargs):
        if isinstance(file, (str, os.PathLike)) and os.fspath(file) == target and "+" in mode:
            raise PermissionError(13, "denied")
        return real_open(file, mode, *args, **kwargs)

    monkeypatch.setattr(builtins, "open", fake_open)


def _break_mkstemp(monkeypatch, target):
    monkeypatch.setattr(tempfile, "mkstemp", _raiser(PermissionError(13, "denied")))


def _break_replace_denied(monkeypatch, target):
    monkeypatch.setattr(os, "replace", _raiser(PermissionError(13, "denied")))


def _break_replace_oserror(monkeypatch, target):
    monkeypatch.setattr(os, "replace", _raiser(OSError(5, "io error")))


@pytest.mark.parametrize("breaker", [_break_open, _break_mkstemp, _break_replace_denied,
                                     _break_replace_oserror])
def test_an_existing_file_that_cannot_be_replaced_keeps_its_bytes(tmp_path, monkeypatch, breaker):
    # edges 3 and 5: the old file stays exactly as it was and no temp file is left behind
    env_file = tmp_path / "env.sh"
    original = ("# keep\n%s\n" % _export(HOST, "old")).encode("utf-8")
    env_file.write_bytes(original)
    os.chmod(env_file, 0o640)
    mode = stat.S_IMODE(env_file.stat().st_mode)
    mod = _load_hook()
    monkeypatch.setenv("CLAUDE_ENV_FILE", str(env_file))
    with monkeypatch.context() as broken:
        breaker(broken, os.path.realpath(env_file))
        assert mod._rewrite_env_file(str(env_file), [(HOST, _export(HOST, "new"))]) is False
        _start(mod, monkeypatch, _payload(tmp_path, tmp_path / "t.jsonl"))
    assert env_file.read_bytes() == original
    assert stat.S_IMODE(env_file.stat().st_mode) == mode
    assert _no_tmp(tmp_path)


def test_a_missing_folder_is_false_and_creates_nothing(tmp_path, monkeypatch):
    # edge 2
    env_file = tmp_path / "no-such-folder" / "env.sh"
    mod = _load_hook()
    assert mod._rewrite_env_file(str(env_file), [(HOST, _export(HOST, "x"))]) is False
    monkeypatch.setenv("CLAUDE_ENV_FILE", str(env_file))
    _start(mod, monkeypatch, _payload(tmp_path, tmp_path / "t.jsonl"))
    assert not (tmp_path / "no-such-folder").exists()
    assert _no_tmp(tmp_path)


@pytest.mark.parametrize("kind", ["fifo", "directory"])
def test_a_target_that_is_not_a_regular_file_is_false_and_never_read(tmp_path, monkeypatch, kind):
    # edge 4: opening a FIFO for reading would block, so the hook must not open it at all
    target = tmp_path / "env-target"
    if kind == "fifo":
        os.mkfifo(str(target))
    else:
        target.mkdir()
    opened = []
    real_open = builtins.open

    def spy_open(file, *args, **kwargs):
        opened.append(file)
        return real_open(file, *args, **kwargs)

    mod = _load_hook()
    monkeypatch.setenv("CLAUDE_ENV_FILE", str(target))
    with monkeypatch.context() as spying:
        spying.setattr(builtins, "open", spy_open)
        assert mod._rewrite_env_file(str(target), [(HOST, _export(HOST, "x"))]) is False
        _start(mod, monkeypatch, _payload(tmp_path, tmp_path / "t.jsonl"))
    named = [p for p in opened if isinstance(p, (str, os.PathLike))]
    assert [p for p in named if os.fspath(p) == str(target)] == []
    if kind == "fifo":
        assert stat.S_ISFIFO(target.lstat().st_mode)
    else:
        assert list(target.iterdir()) == []
    assert _no_tmp(tmp_path)


def test_a_missing_file_is_created_holding_only_the_new_records(tmp_path):
    # edge 1
    env_file = tmp_path / "env.sh"
    records = [(HOST, _export(HOST, "m")), (PASS, "unset %s" % PASS)]
    assert _load_hook()._rewrite_env_file(str(env_file), records) is True
    assert env_file.read_text(encoding="utf-8") == _blocked(
        ["unset %s" % PASS], [], [_export(HOST, "m")])
    assert stat.S_IMODE(env_file.stat().st_mode) & 0o600 == 0o600
    assert _no_tmp(tmp_path)


def test_the_mode_of_an_existing_file_is_kept_and_a_symlink_is_followed(tmp_path):
    real = tmp_path / "real.sh"
    real.write_text("# x\n", encoding="utf-8")
    os.chmod(real, 0o604)
    link = tmp_path / "link.sh"
    os.symlink(str(real), str(link))
    assert _load_hook()._rewrite_env_file(str(link), [(HOST, _export(HOST, "m"))]) is True
    assert link.is_symlink() and not real.is_symlink()
    assert stat.S_IMODE(real.stat().st_mode) == 0o604
    assert real.read_text(encoding="utf-8") == _blocked([], ["# x"], [_export(HOST, "m")])


def test_a_record_with_a_line_break_is_refused_and_the_file_is_unchanged(tmp_path):
    # the blocks are read line by line, so a record must be one line; no value the hook writes
    # holds a line break (the transcript path is refused with one, the others are shaped)
    env_file = tmp_path / "env.sh"
    env_file.write_bytes(b"# keep\n")
    hook = _load_hook()
    for value in ("two\nlines", "carriage\rreturn"):
        assert hook._rewrite_env_file(str(env_file), [(HOST, _export(HOST, value))]) is False
    assert env_file.read_bytes() == b"# keep\n"
    assert _no_tmp(tmp_path)


# --- 8. bytes the hook did not write ---------------------------------------------------------

def test_invalid_utf8_and_carriage_returns_in_foreign_lines_are_copied_unchanged(tmp_path):
    env_file = tmp_path / "env.sh"
    foreign = b"# \xff\xfe bad\r\nexport OTHER=a\rb\n\x00\x80 raw\n"
    env_file.write_bytes(foreign + _export(HOST, "old").encode("utf-8") + b"\n")
    assert _load_hook()._rewrite_env_file(str(env_file), [(HOST, _export(HOST, "new"))]) is True
    assert env_file.read_bytes() == foreign + _blocked([], [], [_export(HOST, "new")]).encode()


def test_an_unterminated_final_foreign_line_gets_a_newline_before_the_new_block(tmp_path):
    env_file = tmp_path / "env.sh"
    env_file.write_bytes(b"# comment")
    new = _export(HOST, "after comment")
    assert _load_hook()._rewrite_env_file(str(env_file), [(HOST, new)]) is True
    assert env_file.read_bytes() == b"# comment\n" + _blocked([], [], [new]).encode()
    assert _sourced(env_file, HOST) == "after comment"


def test_an_owned_export_whose_quote_never_closes_is_kept_as_foreign(tmp_path):
    env_file = tmp_path / "env.sh"
    seed = ("export %s='never closes\nexport OTHER=1\n" % HOST).encode("utf-8")
    env_file.write_bytes(seed)
    new = _export(HOST, "new")
    assert _load_hook()._rewrite_env_file(str(env_file), [(HOST, new)]) is True
    assert env_file.read_bytes() == seed + _blocked([], [], [new]).encode()


def test_forms_the_hook_does_not_write_are_foreign(tmp_path):
    env_file = tmp_path / "env.sh"
    near = ["unset %s " % PASS, "unset %s" % MARKER, "export %s=x" % PASS, "  export %s=x" % HOST,
            "export %s_X=1" % HOST, "export %s=a b" % TRANSCRIPT, "unset %s # c" % PASS,
            "export %s" % FROM]
    env_file.write_text("\n".join(near) + "\n", encoding="utf-8")
    records = [(HOST, _export(HOST, "n")), (PASS, "unset %s" % PASS)]
    assert _load_hook()._rewrite_env_file(str(env_file), records) is True
    assert env_file.read_text(encoding="utf-8") == _blocked(
        ["unset %s" % PASS], near, [_export(HOST, "n")])


def test_an_owned_export_chained_to_a_second_statement_is_kept_whole(tmp_path):
    # a `;` (or `&&`) inside the line makes it more than the hook's record: the whole line is kept,
    # and the second statement still runs when the file is sourced
    env_file = tmp_path / "env.sh"
    chained = ["export %s=old;export KEPT=one" % HOST, "export %s=old && export KEPT2=two" % HOST,
               "unset %s;export KEPT3=three" % PASS,
               # shlex reads this as two tokens, `export` and `NAME=old;KEPT4=four`
               "export %s=old;KEPT4=four" % HOST]
    env_file.write_text("\n".join(chained) + "\n", encoding="utf-8")
    records = [(HOST, _export(HOST, "new")), (PASS, "unset %s" % PASS)]
    assert _load_hook()._rewrite_env_file(str(env_file), records) is True
    assert env_file.read_text(encoding="utf-8") == _blocked(
        ["unset %s" % PASS], chained, [_export(HOST, "new")])
    assert _sourced(env_file, "KEPT") == "one"
    assert _sourced(env_file, "KEPT3") == "three"
    assert _sourced(env_file, "KEPT4") == "four"
    assert _sourced(env_file, HOST) == "new"


def test_a_record_shaped_line_inside_a_foreign_quoted_value_is_part_of_that_value(tmp_path):
    # the one-time read of an earlier release's file takes whole statements, so a line inside
    # another variable's value is never taken for the hook's own record
    env_file = tmp_path / "env.sh"
    foreign = ("export OTHER='first\n%s\nunset %s\nlast'\n" % (_export(MARKER, "example"), PASS)
               + 'export DQ="a\n%s\nb"\n' % _export(HOST, "inside"))
    real_marker = _export(MARKER, "real-marker")
    env_file.write_text(real_marker + "\n" + foreign, encoding="utf-8")
    records = [(HOST, _export(HOST, "new")), (PASS, "unset %s" % PASS)]
    assert _load_hook()._rewrite_env_file(str(env_file), records) is True
    assert env_file.read_text(encoding="utf-8") == _blocked(
        ["unset %s" % PASS], foreign.rstrip("\n").split("\n"), [_export(HOST, "new"), real_marker])
    assert _sourced(env_file, MARKER) == "real-marker"
    assert _sourced(env_file, "OTHER") == "first\n%s\nunset %s\nlast" % (
        _export(MARKER, "example"), PASS)


def test_once_the_blocks_exist_nothing_outside_them_is_touched(tmp_path):
    # after the first rewrite the hook reads only its own blocks: foreign shell of any shape, with
    # record-shaped lines in it, is kept byte for byte across later starts
    env_file = tmp_path / "env.sh"
    hook = _load_hook()
    records = [(HOST, _export(HOST, "first")), (PASS, "unset %s" % PASS)]
    assert hook._rewrite_env_file(str(env_file), records) is True
    foreign = ["cat <<'END NOTE' >/dev/null", "It's data", "unset %s" % PASS,
               _export(HOST, "inside-a-here-document"), "END NOTE",
               "x=$((1<<2))", "printf '%%s\\n' \"%s\" >/dev/null" % _export(MARKER, "printed"),
               "export OTHER='a", _export(HOST, "inside-a-value"), "b'"]
    with open(env_file, "a", encoding="utf-8") as fh:
        fh.write("\n".join(foreign) + "\n")
    for value in ("second", "third"):
        records = [(HOST, _export(HOST, value)), (PASS, "unset %s" % PASS)]
        assert hook._rewrite_env_file(str(env_file), records) is True
    assert env_file.read_text(encoding="utf-8") == _blocked(
        ["unset %s" % PASS], foreign, [_export(HOST, "third")])
    assert _sourced(env_file, HOST) == "third"
    assert _sourced(env_file, "OTHER") == "a\n%s\nb" % _export(HOST, "inside-a-value")


def test_an_unclosed_quote_before_a_large_suffix_is_read_in_one_pass(tmp_path, monkeypatch):
    # an interrupted legacy append leaves an open quote; no lexer runs on what follows, and the old
    # records after it are still taken out
    env_file = tmp_path / "env.sh"
    seed = "export %s='torn\n" % COPY + "".join(
        "%s\n" % _export(HOST, "v%d" % i) for i in range(3000))
    env_file.write_text(seed, encoding="utf-8")
    mod = _load_hook()
    calls = []
    real_split = shlex.split

    def counting_split(text, *args, **kwargs):
        calls.append(len(text))
        return real_split(text, *args, **kwargs)

    with monkeypatch.context() as counting:
        counting.setattr(mod.shlex, "split", counting_split)
        assert mod._rewrite_env_file(str(env_file), [(HOST, _export(HOST, "new"))]) is True
    assert calls == []
    assert env_file.read_text(encoding="utf-8") == _blocked(
        [], ["export %s='torn" % COPY], [_export(HOST, "new")])


def test_a_new_unset_goes_first_so_every_statement_runs_after_it(tmp_path):
    # the unset must run before every statement that followed any earlier unset, so it opens the
    # file instead of following those statements
    env_file = tmp_path / "env.sh"
    env_file.write_text("export BEFORE=1\nunset %s\nexport HELPER=reads-env\nunset %s\n# tail\n"
                        % (PASS, PASS), encoding="utf-8")
    records = [(PASS, "unset %s" % PASS), (MARKER, _export(MARKER, "m"))]
    assert _load_hook()._rewrite_env_file(str(env_file), records) is True
    assert env_file.read_text(encoding="utf-8") == _blocked(
        ["unset %s" % PASS], ["export BEFORE=1", "export HELPER=reads-env", "# tail"],
        [_export(MARKER, "m")])


def test_a_rewrite_that_does_not_write_the_unset_keeps_it_first(tmp_path):
    # the host-model write runs before the scrub: the unset it does not write still opens the file
    env_file = tmp_path / "env.sh"
    env_file.write_text("unset %s\nexport HELPER=reads-env\nunset %s\n" % (PASS, PASS),
                        encoding="utf-8")
    assert _load_hook()._rewrite_env_file(str(env_file), [(HOST, _export(HOST, "h"))]) is True
    assert env_file.read_text(encoding="utf-8") == _blocked(
        ["unset %s" % PASS], ["export HELPER=reads-env"], [_export(HOST, "h")])


def test_a_here_document_body_is_opaque_and_later_records_are_compacted(tmp_path):
    # an apostrophe in a here-document body is data; a body line shaped like the hook's unset is
    # data too, so it is neither taken out nor taken for the effective unset
    env_file = tmp_path / "env.sh"
    heredoc = [": <<'NOTE'", "It's a note", "unset %s" % PASS, "NOTE", ": <<-EOF", "\tdon't",
               "\tEOF"]
    stale = [_export(HOST, "old%d" % i) for i in range(5)]
    env_file.write_text("\n".join(heredoc + stale) + "\n", encoding="utf-8")
    hook = _load_hook()
    records = [(HOST, _export(HOST, "new")), (PASS, "unset %s" % PASS)]
    for _ in range(2):
        assert hook._rewrite_env_file(str(env_file), records) is True
    assert env_file.read_text(encoding="utf-8") == _blocked(
        ["unset %s" % PASS], heredoc, [_export(HOST, "new")])
    assert _sourced(env_file, HOST) == "new"


def test_the_first_read_skips_quoted_delimiters_here_strings_and_shifts(tmp_path):
    # on an earlier release's file: a here-document whose quoted delimiter holds a space runs to
    # that whole delimiter, `<<<` is a here-string and `$((1<<2))` a shift, neither a here-document;
    # the record-shaped lines inside the here-document stay, the stale records outside go
    env_file = tmp_path / "env.sh"
    foreign = ["cat <<'END NOTE' >/dev/null", "It's data", "unset %s" % PASS,
               _export(HOST, "in-the-body"), "END NOTE", "x=$((1<<2))",
               "cat <<<'it''s' >/dev/null", "y=1"]
    stale = [_export(HOST, "stale"), "unset %s" % PASS]
    env_file.write_text("\n".join(foreign + stale) + "\n", encoding="utf-8")
    records = [(HOST, _export(HOST, "new")), (PASS, "unset %s" % PASS)]
    assert _load_hook()._rewrite_env_file(str(env_file), records) is True
    assert env_file.read_text(encoding="utf-8") == _blocked(
        ["unset %s" % PASS], foreign, [_export(HOST, "new")])


def test_the_first_read_protects_attached_here_documents_and_spaced_shifts(tmp_path):
    # `cat<<EOF` is a here-document though it touches its command, and `$((1 << 2))` or
    # `(( n <<= 1 ))` is arithmetic though its `<<` stands apart; record-shaped body lines stay
    env_file = tmp_path / "env.sh"
    foreign = ["cat<<EOF >/dev/null", "unset %s" % PASS, _export(HOST, "in-the-body"), "EOF",
               "N=$((1 << 2))", "n=1", "(( n <<= 1 ))", "export AFTER=1"]
    stale = [_export(HOST, "stale"), "unset %s" % PASS]
    env_file.write_text("\n".join(foreign + stale) + "\n", encoding="utf-8")
    records = [(HOST, _export(HOST, "new")), (PASS, "unset %s" % PASS)]
    assert _load_hook()._rewrite_env_file(str(env_file), records) is True
    assert env_file.read_text(encoding="utf-8") == _blocked(
        ["unset %s" % PASS], foreign, [_export(HOST, "new")])


def test_a_block_record_this_start_cannot_name_is_kept_in_its_block(tmp_path, monkeypatch):
    # when the cloud helper cannot be imported, the blocks' cloud records (the pass unset among
    # them) are kept as they were, each in the block its verb belongs to
    env_file = tmp_path / "env.sh"
    hook = _load_hook()
    copy = _export(COPY, json.dumps({"session": SESSION}))
    records = [(HOST, _export(HOST, "first")), (PASS, "unset %s" % PASS),
               (MARKER, _export(MARKER, "m")), (COPY, copy)]
    assert hook._rewrite_env_file(str(env_file), records) is True
    with monkeypatch.context() as no_pass:
        no_pass.setitem(sys.modules, "cloud_pass", None)
        assert hook._rewrite_env_file(str(env_file), [(HOST, _export(HOST, "second"))]) is True
    assert env_file.read_text(encoding="utf-8") == _blocked(
        ["unset %s" % PASS], [], [_export(HOST, "second"), _export(MARKER, "m"), copy])


def test_marker_text_around_foreign_data_is_not_taken_for_a_block(tmp_path):
    # a pair of marker lines with anything but records between them is someone else's text
    env_file = tmp_path / "env.sh"
    hook = _load_hook()
    begin, end = (m.decode() for m in hook._EXPORT_BLOCK)
    foreign = ["export DOC='", begin, "free text, not a record", end, "'"]
    env_file.write_text("\n".join(foreign) + "\n", encoding="utf-8")
    assert hook._rewrite_env_file(str(env_file), [(HOST, _export(HOST, "new"))]) is True
    assert env_file.read_text(encoding="utf-8") == _blocked([], foreign, [_export(HOST, "new")])
    assert _sourced(env_file, "DOC") == "\n%s\nfree text, not a record\n%s\n" % (begin, end)


def test_a_hash_after_an_escaped_space_is_not_a_comment(tmp_path):
    # `\ #tag` keeps the hash inside the word, so the quote after it opens a real string that the
    # next line closes; the stale record after that assignment is still taken out
    env_file = tmp_path / "env.sh"
    foreign = ["export SESSION_HELP=prefix\\ #tag'first", "last'"]
    env_file.write_text("\n".join(foreign + [_export(HOST, "stale")]) + "\n", encoding="utf-8")
    hook = _load_hook()
    for _ in range(2):
        assert hook._rewrite_env_file(str(env_file), [(HOST, _export(HOST, "new"))]) is True
    assert env_file.read_text(encoding="utf-8") == _blocked([], foreign, [_export(HOST, "new")])
    assert _sourced(env_file, "SESSION_HELP") == "prefix #tagfirst\nlast"
    assert _sourced(env_file, HOST) == "new"


def test_a_failed_scrub_says_so_and_the_section_names_the_visible_pass(tmp_path, monkeypatch, capsys):
    env_file = tmp_path / "env.sh"
    env_file.write_bytes(b"# keep\n")
    monkeypatch.setenv("CLAUDE_ENV_FILE", str(env_file))
    mod = _load_hook()
    monkeypatch.setattr(mod, "_rewrite_env_file", lambda *_a, **_k: False)
    refused = {"action": "refused", "reason": "pass-can-renew"}
    assert mod._scrub_pass_env(refused) is False
    assert "could not scrub pass env" in capsys.readouterr().err
    section = mod._append_reviewer_pass_section("boot", refused, None, scrubbed=False)
    assert "could not be placed (pass-can-renew)" in section
    assert "may still be visible to processes in this session" in section
    assert "may still be visible" not in mod._append_reviewer_pass_section(
        "boot", refused, None, scrubbed=True)
    assert env_file.read_bytes() == b"# keep\n"


def test_an_unencodable_record_is_false_and_the_file_is_unchanged(tmp_path):
    env_file = tmp_path / "env.sh"
    env_file.write_bytes(b"# keep\n")
    bad = "export %s=%s" % (HOST, chr(0xDCFF))
    assert _load_hook()._rewrite_env_file(str(env_file), [(HOST, bad)]) is False
    assert env_file.read_bytes() == b"# keep\n"
    assert _no_tmp(tmp_path)


def test_only_the_three_host_model_names_are_owned_when_cloud_pass_cannot_be_imported(
        tmp_path, monkeypatch):
    env_file = tmp_path / "env.sh"
    seed = ["unset %s" % PASS, "unset %s" % PASS, _export(COPY, "{}"), _export(COPY, "{}"),
            _export(MARKER, "m")]
    env_file.write_text("\n".join(seed + [_export(HOST, "old")]) + "\n", encoding="utf-8")
    mod = _load_hook()
    with monkeypatch.context() as no_pass:
        no_pass.setitem(sys.modules, "cloud_pass", None)
        assert mod._rewrite_env_file(str(env_file), [(HOST, _export(HOST, "new"))]) is True
    # the cloud names are not owned, so even their duplicates stay as they were
    assert env_file.read_text(encoding="utf-8") == _blocked([], seed, [_export(HOST, "new")])


# --- 9. an earlier release's multi-line value ------------------------------------------------

def test_a_multi_line_quoted_value_from_an_earlier_release_is_kept_and_the_new_value_wins(tmp_path):
    # a record is one line now; a multi-line one (never written by a release, since the values are
    # single-line) is kept whole as foreign text, and the export block after it decides the value
    env_file = tmp_path / "env.sh"
    multi = _export(HOST, "line one\nline two\nline three")
    assert multi.count("\n") == 2
    env_file.write_text("export OTHER=1\n%s\n# after\n" % multi, encoding="utf-8")
    new = _export(HOST, "new")
    assert _load_hook()._rewrite_env_file(str(env_file), [(HOST, new)]) is True
    assert env_file.read_text(encoding="utf-8") == _blocked(
        [], ["export OTHER=1"] + multi.split("\n") + ["# after"], [new])
    assert _sourced(env_file, HOST) == "new"


def test_a_multi_line_value_of_a_name_not_written_is_kept_whole(tmp_path):
    env_file = tmp_path / "env.sh"
    older = _export(MARKER, "older\nvalue")
    newer = _export(MARKER, "newer\nvalue")
    env_file.write_text("%s\n# between\n%s\n" % (older, newer), encoding="utf-8")
    assert _load_hook()._rewrite_env_file(str(env_file), [(HOST, _export(HOST, "h"))]) is True
    assert env_file.read_text(encoding="utf-8") == _blocked(
        [], older.split("\n") + ["# between"] + newer.split("\n"), [_export(HOST, "h")])
    assert _sourced(env_file, MARKER) == "newer\nvalue"


# --- 10. the real hook in a cloud subprocess, on a reused file -------------------------------

def _real_world(tmp_path):
    home, codex, repo = tmp_path / "home", tmp_path / "codex", tmp_path / "repo"
    for path in (home, codex, repo):
        path.mkdir()
    base = {"PATH": os.environ.get("PATH", ""), "GIT_CONFIG_GLOBAL": os.devnull,
            "GIT_CONFIG_NOSYSTEM": "1"}
    subprocess.run(["git", "init", "-q", str(repo)], check=True, capture_output=True, env=base)
    env_file = tmp_path / "claude-env"
    env_file.write_text("")
    env = dict(base, HOME=str(home), CODEX_HOME=str(codex), CLAUDE_CONFIG_DIR=str(home / "cfg"),
               CLAUDE_ENV_FILE=str(env_file), PYTHONDONTWRITEBYTECODE="1",
               CLAUDE_CODE_REMOTE="true")
    link = tmp_path / "plugin-link"
    os.symlink(_PLUGIN, str(link))
    return env_file, env, repo, link


def _run_real(tmp_path, env, repo, link):
    payload = {"source": "startup", "cwd": str(repo), "session_id": SESSION,
               "transcript_path": str(tmp_path / "transcript.jsonl")}
    done = subprocess.run([sys.executable, "-B", str(link / "hooks" / "session_start.py")],
                          input=json.dumps(payload), cwd=str(repo), env=env, capture_output=True,
                          text=True, timeout=120)
    assert done.returncode == 0, done.stderr


def test_the_real_cloud_hook_reuses_one_file_across_three_runs(tmp_path):
    env_file, env, repo, link = _real_world(tmp_path)
    _run_real(tmp_path, env, repo, link)
    after_first = env_file.stat().st_size
    _run_real(tmp_path, env, repo, link)
    _run_real(tmp_path, env, repo, link)
    assert env_file.stat().st_size == after_first
    lines = _lines(env_file)
    for name in FIVE:
        assert len(_records(lines, name)) == 1, name
    assert _records(lines, MARKER) == []
    copy = _records(lines, COPY)[0]
    record = json.loads(shlex.split(copy[len("export %s=" % COPY):])[0])
    assert record["session"] == SESSION
