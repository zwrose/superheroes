import json
import os
import re

import pytest

_PLUGIN = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _load_manifest():
    with open(os.path.join(_PLUGIN, ".claude-plugin", "plugin.json")) as fh:
        return json.load(fh)


def _check_manifest(m):
    assert m["name"] == "superheroes"
    # Assert the version is well-formed SemVer, not a frozen literal — release-please
    # bumps this on every release, so pinning a specific value breaks releasability.
    assert re.fullmatch(r"\d+\.\d+\.\d+", m["version"]), m["version"]
    assert m["description"] and isinstance(m["description"], str)
    # The author is display metadata, not an identifier matched elsewhere: check its shape,
    # not a frozen literal. validate_hosts.py keeps the Claude and Codex authors equal.
    assert isinstance(m["author"]["name"], str) and m["author"]["name"].strip(), m["author"]


def test_manifest_is_valid_and_named_superheroes():
    _check_manifest(_load_manifest())


def test_manifest_check_takes_any_author_name_and_refuses_a_blank_one():
    m = _load_manifest()
    m["author"]["name"] = "Example Studio"
    _check_manifest(m)
    m["author"]["name"] = "   "
    with pytest.raises(AssertionError):
        _check_manifest(m)
