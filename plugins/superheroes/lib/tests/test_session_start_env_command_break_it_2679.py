"""Compaction preserves an existing shell line that contains a foreign assignment."""
import importlib.util
import io
import json
import subprocess
import sys
from pathlib import Path


def test_resume_keeps_the_assignment_after_an_owned_export(tmp_path, monkeypatch):
    # axis: a semicolon terminates the export even when neither side has whitespace.
    plugin = Path(__file__).resolve().parents[2]
    monkeypatch.syspath_prepend(str(plugin / "lib"))
    import host_model

    env_file = tmp_path / "session-env.sh"
    foreign = f"export {host_model.HOST_MODEL_ENV}=old;SESSION_LABEL=kept\n"
    env_file.write_text(foreign, encoding="utf-8")
    monkeypatch.delenv("CLAUDE_CODE_REMOTE", raising=False)
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "config"))
    monkeypatch.setenv("CLAUDE_ENV_FILE", str(env_file))
    monkeypatch.setenv("SUPERHEROES_NO_CACHE_SWEEP", "1")
    monkeypatch.setattr(sys, "argv", ["session_start.py"])
    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps({
        "source": "resume", "cwd": str(tmp_path), "model": "new-model",
    })))
    spec = importlib.util.spec_from_file_location(
        "session_start_env_command_2679", plugin / "hooks" / "session_start.py",
    )
    hook = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(hook)

    assert hook.main() == 0
    sourced = subprocess.run(
        ["/bin/sh", "-ec", '. "$1"\nprintf "%s" "$SESSION_LABEL"',
         "source-session-env", str(env_file)],
        env={}, capture_output=True, text=True, check=True, timeout=10,
    )
    assert sourced.stdout == "kept"
