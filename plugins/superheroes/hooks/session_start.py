#!/usr/bin/env python3
"""SessionStart hook (best-effort, non-fatal). Two responsibilities, both delivered via
`additionalContext`. The second is cloud-only: place the reviewer pass (`cloud_pass.place`) so
review seats can run, and append a short `### Reviewer pass` section saying whether it is in
place. The first:

**Bootstrap (ALWAYS — all four sources `startup|resume|clear|compact`).** Inject
the two records only this bootstrap uniquely supplies — the resolved ABSOLUTE
plugin + host-tool-map roots (so a skill's
`${CLAUDE_PLUGIN_ROOT}/hosts/<host>-tools.md` Read lands on the
real file) and the distilled covenant — plus nothing the harness already loads.
Current Claude Code natively supplies project/user CLAUDE.md, the env block, and
the MEMORY.md head on all spawn paths (probe-verified #627 F1, Claude Code
2.1.219). Assembled by `session_context` — best-effort, never raises. This runs
FIRST and UNCONDITIONALLY; it must NOT be gated behind a work-item lookup, or it
would be suppressed on exactly the compacted-discovery path it exists for.

When `CLAUDE_ENV_FILE` is set, writes three exports on every start, replacing the lines it wrote at
earlier starts so the file holds one current copy of each (#2679) (best-effort, never raises):
`SUPERHEROES_HOST_MODEL` from the payload (empty when it names none), and the session transcript's
path and its byte size at this start (`SUPERHEROES_SESSION_TRANSCRIPT`,
`SUPERHEROES_SESSION_TRANSCRIPT_FROM`), from which seat composition reads the model when the start
event named none (#2110). The hook never reads the transcript for a model itself. Always exits 0.

**Start copy record (cloud only, #2612).** Run as a script in a cloud session
(`CLAUDE_CODE_REMOTE=true`), the hook installs an audit hook before its first plugin import. It notes
each plugin file it opens, the moment it opens it, with the real folder the plugin link points to
then, and ends by writing one `SUPERHEROES_START_COPY` export to `CLAUDE_ENV_FILE`, replacing the line
it wrote at an earlier start so the file holds one current copy (#2679): a JSON record
bound to the payload's session id. The cloud check reads it back, so it can fail a start part that
was loaded from an older plugin copy than the release it expects. The hook's own part is credited only
when its running code equals the file at the folder the link pointed to at the start. It opens nothing
outside `cloud_setup_text.START_HOOK_READS`, and it never raises.
"""
import argparse
import json
import os
import shlex
import stat
import sys
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lib"))

# The plugin folder as the host's link names it; `_PLUGIN_ROOT` below is the same expression.
_LINK_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_OWN_PART = "hooks/session_start.py"
_PYC_DIR = "__pycache__"


def _plugin_part(path, link_root, roots, current):
    """(plugin-relative part, the real folder it was opened from) for an opened `path`, or None
    when the path is outside the plugin. The part comes from the path under the link, else from its
    real path under a folder already seen or under the current real folder."""
    abspath = os.path.abspath(path)
    link_prefix = link_root.rstrip(os.sep) + os.sep
    if abspath.startswith(link_prefix):
        rel, root = abspath[len(link_prefix):], current
    else:
        real = os.path.realpath(path)
        rel, root = None, None
        for candidate in list(roots) + [current]:
            prefix = candidate.rstrip(os.sep) + os.sep
            if real.startswith(prefix):
                rel, root = real[len(prefix):], candidate
                break
        if rel is None:
            return None
    pieces = [piece for piece in rel.split(os.sep) if piece]
    if not pieces or ".." in pieces:
        return None
    if len(pieces) >= 2 and pieces[-2] == _PYC_DIR and pieces[-1].endswith(".pyc"):
        pieces = pieces[:-2] + [pieces[-1].split(".")[0] + ".py"]
    elif pieces[-1].endswith(".pyc"):
        # a bytecode file beside its source, or with no source at all, is credited as the source
        # part it stands for, so a sourceless module is judged against that part and never skipped
        pieces = pieces[:-1] + [pieces[-1].split(".")[0] + ".py"]
    return "/".join(pieces), root


def _start_recorder(link_root):
    """(audit function, state). `state["roots"]` lists the real folders the plugin link resolved to
    when a file was opened, and `state["parts"]` maps each plugin-relative part (forward slashes) to
    the set of indexes into `roots` it was opened from. The audit function notes only `open` events
    on a path (never a file descriptor), maps a bytecode file to its source, skips directories and
    anything outside the plugin, stops once `state["stopped"]` is set, and never raises: an audit
    hook that raises aborts the open it watches."""
    state = {"roots": [], "parts": {}, "stopped": False}

    def audit(event, args):
        try:
            if state["stopped"] or event != "open":
                return
            target = args[0]
            if not isinstance(target, (str, bytes, os.PathLike)):
                return
            path = os.fsdecode(target)
            current = os.path.realpath(link_root)
            found = _plugin_part(path, link_root, state["roots"], current)
            if found is None or os.path.isdir(path):
                return
            part, root = found
            if root not in state["roots"]:
                state["roots"].append(root)
            state["parts"].setdefault(part, set()).add(state["roots"].index(root))
        except Exception:
            pass

    return audit, state


def _own_copy_matches(code, root):
    """True when `code` equals the hook file at `<root>/hooks/session_start.py`, compiled with no
    inherited flags. A code object does not compare its file name, so a copy of the same bytes under
    another folder is equal. Any failure is False."""
    try:
        path = os.path.join(root, "hooks", "session_start.py")
        with open(path, "rb") as fh:
            source = fh.read()
        return compile(source, path, "exec", dont_inherit=True) == code
    except Exception:
        return False


_START_ROOT = None
_OWN_CODE = None
_RECORDER = None
if __name__ == "__main__" and os.environ.get("CLAUDE_CODE_REMOTE") == "true":
    _START_ROOT = os.path.realpath(_LINK_ROOT)
    _OWN_CODE = sys._getframe(0).f_code
    _audit, _RECORDER = _start_recorder(_LINK_ROOT)
    sys.addaudithook(_audit)

import host_model  # noqa: E402

_PLUGIN_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_SOURCES = {"startup", "resume", "clear", "compact"}


def _unattributed(modules, link_root, state):
    """The plugin parts of loaded `modules` that no recorded open credits to a copy: a module whose
    code came from a place the recorder does not see (bytecode under `sys.pycache_prefix`, or any
    other cache) ran without its source being opened. Sorted; the hook's own part is left out, since
    its own comparison credits it. Never raises; a module it cannot read is skipped."""
    found = set()
    current = os.path.realpath(link_root)
    for module in modules:
        try:
            path = getattr(module, "__file__", None)
            if not isinstance(path, str):
                continue
            got = _plugin_part(path, link_root, state["roots"], current)
            if got is not None and got[0] != _OWN_PART and got[0] not in state["parts"]:
                found.add(got[0])
        except Exception:
            continue
    return sorted(found)


def _owned_env_names():
    """{name: "export" | "unset"} for the records this hook writes to `CLAUDE_ENV_FILE`. When
    `cloud_pass` cannot be imported, only the three host-model names are owned."""
    owned = {host_model.HOST_MODEL_ENV: "export", host_model.TRANSCRIPT_ENV: "export",
             host_model.TRANSCRIPT_FROM_ENV: "export"}
    try:
        import cloud_pass
        extra = {cloud_pass.PASS_ENV: "unset", cloud_pass.PASS_MARKER_ENV: "export",
                 cloud_pass.START_COPY_ENV: "export"}
        owned.update(extra)
    except Exception:
        pass
    return owned


# The hook's records sit in two marked blocks, read and written as lines this hook wrote; once they
# exist, nothing outside them is read as shell. The unset block opens the file, so the unset runs
# before every other statement; the export block closes it, so its values are the ones left in force.
_UNSET_BLOCK = (b"# superheroes session start: unsets, rewritten at every start",
                b"# superheroes session start: end of unsets")
_EXPORT_BLOCK = (b"# superheroes session start: exports, rewritten at every start",
                 b"# superheroes session start: end of exports")


_WORD_ENDS = " \t;&|()<>"


def _heredoc_delimiter(text, pos):
    """(delimiter, strip_tabs, index after it) for the here-document operator at `text[pos:]`
    (`<<` or `<<-`, not the `<<<` here-string), or None. Quotes and backslashes in the delimiter
    word are removed, as the shell does."""
    if not text.startswith("<<", pos) or text.startswith("<<<", pos):
        return None
    pos += 2
    strip_tabs = text.startswith("-", pos)
    pos += strip_tabs
    while pos < len(text) and text[pos] in " \t":
        pos += 1
    word = []
    quote = None
    while pos < len(text) and (quote or text[pos] not in _WORD_ENDS):
        ch = text[pos]
        if quote:
            if ch == quote:
                quote = None
            else:
                word.append(ch)
        elif ch in "'\"":
            quote = ch
        elif ch != "\\":
            word.append(ch)
        pos += 1
    delimiter = "".join(word)
    return (delimiter, strip_tabs, pos) if delimiter else None


def _statement_spans(lines):
    """(start, end) index pairs of the shell statements the physical `lines` (bytes, no LF) make,
    found in one pass; used only on a file from an earlier release, before the hook's blocks exist.
    A statement runs on past a line that ends inside a single- or double-quoted string or on an
    unquoted trailing backslash, so a line inside another statement's quoted value is never read as
    a statement of its own; a here-document body runs, unscanned, to its delimiter line. A `#` that
    starts a word outside quotes ends that line's scan. A statement still open at end of file is a
    construct this scan cannot follow, so its lines are given back one per span: the old records
    after it are still taken out."""
    spans, start = [], 0
    single = double = False
    pending = []
    arithmetic = 0
    index = 0
    while index < len(lines):
        text = lines[index].decode("utf-8", errors="surrogateescape")
        escaped = False
        boundary = not (single or double)
        pos = 0
        while pos < len(text):
            ch = text[pos]
            literal = escaped
            if single:
                single = ch != "'"
            elif escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif double:
                double = ch != '"'
            elif ch == "'":
                single = True
            elif ch == '"':
                double = True
            elif ch == "#" and boundary:
                break
            elif ch in "$(" and text.startswith("((", pos + (ch == "$")):
                # `$((` or `((` opens arithmetic, where `<<` is a shift
                arithmetic += 1
                pos += 2 + (ch == "$")
                boundary = True
                continue
            elif ch == ")" and arithmetic and text.startswith("))", pos):
                arithmetic -= 1
                pos += 2
                boundary = True
                continue
            elif ch == "<" and text.startswith("<<<", pos):
                # a here-string, not a here-document
                pos += 3
                boundary = False
                continue
            elif ch == "<" and not arithmetic:
                # outside arithmetic `<<` is a here-document, attached to its command or not
                found = _heredoc_delimiter(text, pos)
                if found is not None:
                    pending.append(found[:2])
                    pos = found[2]
                    boundary = False
                    continue
            # an escaped character, a quote and anything inside quotes never end a word
            boundary = not (literal or single or double or escaped) and ch in _WORD_ENDS
            pos += 1
        index += 1
        if single or double or escaped:
            continue
        while pending and index < len(lines):
            delimiter, strip_tabs = pending[0]
            body = lines[index].decode("utf-8", errors="surrogateescape")
            if (body.lstrip("\t") if strip_tabs else body) == delimiter:
                pending.pop(0)
            index += 1
        if pending:
            break
        spans.append((start, index))
        start = index
    if start < len(lines):
        spans.extend((line, line + 1) for line in range(start, len(lines)))
    return spans


def _owned_line(text, owned):
    """The owned name whose record the one physical line `text` is, or None. A record is only the
    exact line this hook writes: `unset NAME`, or `export NAME=` followed by `shlex.quote` of its
    value, so a line carrying anything more (a second command after `;`, a comment) is not one. No
    lexer runs: the quoted form is undone by hand and quoted again, in linear time."""
    for name, kind in owned.items():
        if kind == "unset":
            if text == "unset " + name:
                return name
            continue
        prefix = "export %s=" % name
        if not text.startswith(prefix):
            continue
        rest = text[len(prefix):]
        value = rest
        if len(rest) >= 2 and rest[0] == "'" and rest[-1] == "'":
            value = rest[1:-1].replace("'\"'\"'", "'")
        return name if shlex.quote(value) == rest else None
    return None


def _record_name(raw):
    """The name a block line (bytes) sets or unsets: `unset NAME` or `export NAME=...`, else None."""
    text = raw.decode("utf-8", errors="surrogateescape")
    if text.startswith("unset ") and " " not in text[len("unset "):]:
        return text[len("unset "):] or None
    if text.startswith("export ") and "=" in text:
        name = text[len("export "):text.index("=")]
        return name if name and " " not in name else None
    return None


def _take_block(lines, markers):
    """(the lines between the first complete pair of `markers`, `lines` without that block), or
    (None, `lines`) when the file holds no such block. A pair whose inner lines are not all
    records (marker text inside someone else's data) is not a block, and nothing is taken out."""
    begin_marker, end_marker = markers
    try:
        begin = lines.index(begin_marker)
        end = lines.index(end_marker, begin + 1)
    except ValueError:
        return None, lines
    inner = lines[begin + 1:end]
    if any(_record_name(raw) is None for raw in inner):
        return None, lines
    return inner, lines[:begin] + lines[end + 1:]


def _rewrite_env_file(env_file, records):
    """Install `records`, an ordered list of `(name, line)` (one line, without its newline), as the
    newest copy of each name in `env_file` (#2679). The file holds one unset block first and one
    export block last, one record per name; a name not written now keeps the record it had. Every
    line outside the blocks is kept, in order. A file with no block (one an earlier release appended
    to) is read once as shell statements and its one-line records are taken out wherever they stand,
    the last export of a name standing as its value. The result is built beside the target and renamed over it, so the file is never
    left partly written, and there is no append fallback: on any failure the old file stays as it
    was. True when the new file is in place. Never raises.

    The host gives each hook its own env file, so this hook is the file's only writer and no lock
    is taken."""
    tmp = None
    try:
        owned = _owned_env_names()
        new_lines = [(name, line.encode("utf-8")) for name, line in records]
        if any(b"\n" in line or b"\r" in line for _name, line in new_lines):
            # the blocks are read line by line; no value this hook writes holds a line break
            return False
        target = os.path.realpath(env_file)
        try:
            old_stat = os.stat(target)
        except FileNotFoundError:
            old_stat = None
        old = b""
        if old_stat is not None:
            if not stat.S_ISREG(old_stat.st_mode):
                return False
            # an unwritable file keeps its bytes: fail here, before anything is built
            open(target, "r+b").close()
            with open(target, "rb") as fh:
                old = fh.read()

        lines = old.split(b"\n")
        # the text after the last LF; empty when the file ends with one
        if lines[-1] == b"":
            lines.pop()
        unset_block, outside = _take_block(lines, _UNSET_BLOCK)
        export_block, outside = _take_block(outside, _EXPORT_BLOCK)
        current = {}
        if unset_block is not None or export_block is not None:
            # the blocks hold this hook's records, every one kept by its own verb, owned now or not
            # (a name this start cannot read stays as it was); every line outside them is left
            for raw in (unset_block or []) + (export_block or []):
                name = _record_name(raw)
                if name is not None:
                    current[name] = raw
            kept = outside
        else:
            # a file from an earlier release: its records are single lines anywhere in the file, and
            # the last export of a name is the value that was in force
            # (whole shell statements, so a record-shaped line inside another statement's value
            # stays part of it; this one-time read is the only place the file is read as shell)
            kept = []
            for start, end in _statement_spans(outside):
                name = None
                if end == start + 1:
                    name = _owned_line(outside[start].decode("utf-8", errors="surrogateescape"),
                                       owned)
                if name is None:
                    kept.extend(outside[start:end])
                else:
                    current[name] = outside[start]
        current.update(new_lines)
        unset_names = {name for name in current if current[name].startswith(b"unset ")}
        unsets = [name for name in current if name in unset_names]
        exports = [name for name in owned if name in current and name not in unset_names]
        exports += [name for name in current if name not in exports and name not in unset_names]

        def block(markers, names):
            if not names:
                return b""
            return b"".join(line + b"\n" for line in
                            [markers[0]] + [current[name] for name in names] + [markers[1]])

        # a last line that had no LF gets one, so the export block starts on its own line
        out = (block(_UNSET_BLOCK, unsets) + b"".join(line + b"\n" for line in kept)
               + block(_EXPORT_BLOCK, exports))

        folder, base = os.path.split(target)
        fd, tmp = tempfile.mkstemp(dir=folder, prefix="." + base + ".", suffix=".tmp")
        try:
            fh = os.fdopen(fd, "wb")
        except Exception:
            os.close(fd)
            raise
        with fh:
            fh.write(out)
            fh.flush()
            os.fsync(fh.fileno())
        if old_stat is not None:
            mode = old_stat.st_mode & 0o7777
        else:
            umask = os.umask(0)
            os.umask(umask)
            mode = 0o666 & ~umask
        os.chmod(tmp, mode)
        os.replace(tmp, target)
        tmp = None
        return True
    except Exception:
        if tmp is not None:
            try:
                os.remove(tmp)
            except Exception:
                pass
        return False


def _write_start_copy(session_id):
    """Write the start copy record to `CLAUDE_ENV_FILE`. Best-effort, never raises. It acts only
    when the recorder is installed, the env file is set and the session id is a non-empty string.
    Recording stops first, so the check's own read of the hook file credits nothing; the hook's own
    part is then set from the comparison of its running code alone."""
    try:
        state = _RECORDER
        env_file = os.environ.get("CLAUDE_ENV_FILE")
        if state is None or not env_file or not isinstance(session_id, str) or not session_id:
            return
        state["stopped"] = True
        import cloud_pass
        if _own_copy_matches(_OWN_CODE, _START_ROOT):
            if _START_ROOT not in state["roots"]:
                state["roots"].append(_START_ROOT)
            state["parts"][_OWN_PART] = {state["roots"].index(_START_ROOT)}
        else:
            state["parts"].pop(_OWN_PART, None)
        record = {"schema": cloud_pass.START_COPY_SCHEMA, "session": session_id,
                  "roots": list(state["roots"]),
                  "parts": {part: sorted(indexes) for part, indexes in state["parts"].items()},
                  "unattributed": _unattributed(list(sys.modules.values()), _LINK_ROOT, state)}
        line = json.dumps(record, sort_keys=True, separators=(",", ":"))
        _rewrite_env_file(env_file, [(cloud_pass.START_COPY_ENV, "export %s=%s" % (
            cloud_pass.START_COPY_ENV, shlex.quote(line)))])
    except Exception:
        pass


def _write_host_model_env(value, transcript, transcript_from):
    env_file = os.environ.get("CLAUDE_ENV_FILE")
    if not env_file:
        return
    try:
        records = [(name, "export %s=%s" % (name, shlex.quote(val)))
                   for name, val in ((host_model.HOST_MODEL_ENV, value),
                                     (host_model.TRANSCRIPT_ENV, transcript),
                                     (host_model.TRANSCRIPT_FROM_ENV, transcript_from))]
        written = _rewrite_env_file(env_file, records)
    except Exception:
        written = False
    if not written:
        sys.stderr.write("superheroes session_start: could not write host model env (OSError)\n")


def _scrub_pass_env(result):
    """After any placement outcome, drop the pass from later shells; export its SHA-256 marker only
    when placed. Best-effort, never raises."""
    try:
        import cloud_pass
        env_file = os.environ.get("CLAUDE_ENV_FILE")
        marker = cloud_pass.pass_marker() if result.get("action") == "placed" else None
        if not env_file or result.get("reason") == "not-a-cloud-session":
            return False
        records = [(cloud_pass.PASS_ENV, "unset %s" % cloud_pass.PASS_ENV)]
        if marker:
            records.append((cloud_pass.PASS_MARKER_ENV,
                            "export %s=%s" % (cloud_pass.PASS_MARKER_ENV, shlex.quote(marker))))
        scrubbed = _rewrite_env_file(env_file, records)
        if not scrubbed:
            sys.stderr.write("superheroes session_start: could not scrub pass env "
                             "(the environment file was not rewritten)\n")
        return scrubbed
    except Exception as exc:
        sys.stderr.write("superheroes session_start: could not scrub pass env (%s)\n"
                         % type(exc).__name__)
        return False


def _append_host_model_section(boot, value):
    if not boot:
        return boot
    if value:
        line = "Host model (read from the session-start hook payload): %s" % value
    else:
        line = (
            "Host model: unknown — the session-start hook payload carried no readable model; "
            "seat composition reads the model from this session's own transcript (turns since "
            "this start) and discloses it on the seat map as host-model-unknown only when that "
            "names none either, falling back to the claude host's family for the families it "
            "cannot read."
        )
    return boot + "\n\n### Host model\n" + line


def _placed_by_parent(result):
    """True when this session holds only the marker and the file at the sign-in path hashes to it:
    a parent session placed the pass and scrubbed the variable. Never raises."""
    if result.get("reason") != "no-pass-in-environment":
        return False
    try:
        import cloud_pass
        return cloud_pass.placed_matches_marker(os.environ)
    except Exception:
        return False


def _parent_placed_line():
    """The section line for a pass a parent session placed, from the placed file's own expiry."""
    import cloud_pass
    try:
        placed = cloud_pass.placed_pass_state(os.environ)
    except Exception:
        placed = {}
    state, lapses = placed.get("state"), placed.get("passLapses")
    if state == "valid":
        return "The reviewer pass is in place; it lapses %s." % lapses
    if state == "lapsed":
        return ("The reviewer pass in place has lapsed (%s), so review seats cannot run here "
                "until a fresh pass is pasted into the environment's variables." % lapses)
    return ("The reviewer pass could not be placed (pass-expiry-unreadable), so review seats "
            "cannot run here until a fresh pass is pasted into the environment's variables.")


def _append_reviewer_pass_section(boot, result, raised, scrubbed=True):
    """Name the reviewer pass's state in the bootstrap — only in a cloud session. Never carries
    the pass itself, only the reason token (or the exception's type name) and the lapse date."""
    if not boot:
        return boot
    if raised is not None:
        # The call raised, so there is no result to read; CLAUDE_CODE_REMOTE is cloud_pass.CLOUD_ENV.
        if os.environ.get("CLAUDE_CODE_REMOTE") != "true":
            return boot
        reason = raised
    elif result.get("reason") == "not-a-cloud-session":
        return boot
    elif result.get("action") == "placed":
        lapses = result.get("passLapses")
        line = ("The reviewer pass is in place; it lapses %s." % lapses if lapses
                else "The reviewer pass is in place; its lapse date could not be read.")
        if not scrubbed:
            line += " The pass is still visible to processes in this session (its variable stayed set)."
        return boot + "\n\n### Reviewer pass\n" + line
    elif result.get("action") == "skipped" and _placed_by_parent(result):
        return boot + "\n\n### Reviewer pass\n" + _parent_placed_line()
    elif result.get("action") == "skipped":
        line = ("No reviewer pass is set in this cloud environment, so review seats cannot run "
                "here until one is pasted into the environment's variables.")
        return boot + "\n\n### Reviewer pass\n" + line
    else:
        reason = result.get("reason")
    line = ("The reviewer pass could not be placed (%s), so review seats cannot run here until a "
            "fresh pass is pasted into the environment's variables." % reason)
    if raised is None and not scrubbed:
        line += (" The unset for the pass could not be written, so the pass may still be visible to "
                 "processes in this session.")
    return boot + "\n\n### Reviewer pass\n" + line


def _bootstrap(cwd, transcript_path, host, source=None, session_id=None):
    """The always-on project-context block. On a TOTAL failure (assemble unimportable/raised),
    return a minimal in-context breadcrumb (B6, #315) rather than '' — so a fully-failed bootstrap
    still leaves the running agent something to read back, not silence (stderr is invisible to it)."""
    try:
        import session_context
        block = session_context.assemble(
            cwd, transcript_path, _PLUGIN_ROOT, host, source=source, session_id=session_id)
        return block if (block and block.strip()) else ""
    except Exception as exc:
        sys.stderr.write("superheroes session_start: bootstrap skipped (%s)\n" % type(exc).__name__)
        return ("## Superheroes session bootstrap\n\n### Bootstrap diagnostics\n"
                "Session bootstrap failed to assemble (%s) — project-context layer not injected."
                % type(exc).__name__)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default="claude")   # only hooks.json (Claude) wires this hook
    args, _ = parser.parse_known_args()

    try:
        payload = json.loads(sys.stdin.read() or "{}")
    except ValueError:
        return 0
    if not isinstance(payload, dict):
        return 0
    source = payload.get("source")
    if source not in _SOURCES:
        return 0
    cwd = payload.get("cwd") or os.getcwd()
    transcript_path = payload.get("transcript_path")

    model = host_model.from_payload(payload)
    session_transcript, session_transcript_from = host_model.transcript_from_payload(payload)
    _write_host_model_env(model, session_transcript, session_transcript_from)

    pass_result, pass_raised, scrubbed = None, None, True
    try:
        import cloud_pass
        pass_result = cloud_pass.place()
        scrubbed = _scrub_pass_env(pass_result)
    except Exception as exc:
        pass_raised = type(exc).__name__
        _scrub_pass_env({})

    boot = _bootstrap(cwd, transcript_path, args.host, source=source,
                      session_id=payload.get("session_id"))   # always-on, gated by nothing
    boot = _append_host_model_section(boot, model)
    boot = _append_reviewer_pass_section(boot, pass_result, pass_raised, scrubbed)
    if boot:
        sys.stdout.write(json.dumps({
            "hookSpecificOutput": {"hookEventName": "SessionStart",
                                   "additionalContext": boot}}) + "\n")
    try:
        import compaction_directive
        compaction_directive.reap(payload.get("session_id"), cwd=cwd)
    except Exception:
        pass
    try:
        import cache_markers
        swept = cache_markers.sweep_stale(_PLUGIN_ROOT)
        if swept:
            sys.stderr.write(
                "superheroes: swept %d stale .in_use marker(s)\n" % swept)
    except Exception:
        pass
    _write_start_copy(payload.get("session_id"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
