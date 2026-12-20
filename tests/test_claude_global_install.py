"""`nestiy claude install --global`: nestiy on by default in every project."""
from __future__ import annotations

import io
import json
import subprocess
import sys
from pathlib import Path

import pytest

from nestiy import cli
from nestiy import install as inst


@pytest.fixture
def home(tmp_path, monkeypatch):
    h = tmp_path / "home"
    h.mkdir()
    monkeypatch.setenv("HOME", str(h))
    monkeypatch.setenv("XDG_CONFIG_HOME", str(h / ".config"))
    monkeypatch.delenv("CLAUDE_CONFIG_DIR", raising=False)
    monkeypatch.setattr(inst, "_git_global_excludes_file", lambda: h / ".config" / "git" / "ignore")
    monkeypatch.setattr(Path, "home", classmethod(lambda cls: h))
    return h


def test_global_install_writes_rules_hooks_and_ignore(home):
    inst.claude_global_install()
    md = (home / ".claude" / "CLAUDE.md").read_text(encoding="utf-8")
    assert "# nestiy (all projects)" in md
    assert "Nestiy is on in every project" in md
    settings = json.loads((home / ".claude" / "settings.json").read_text(encoding="utf-8"))
    starts = settings["hooks"]["SessionStart"]
    assert any(g["matcher"] == "startup|resume" and "hook-guard autobuild" in g["hooks"][0]["command"]
               for g in starts)
    assert {g["matcher"] for g in settings["hooks"]["PreToolUse"]} == {"Bash|Grep", "Read|Glob"}
    assert "nestiy-out/" in (home / ".config" / "git" / "ignore").read_text().splitlines()


def test_global_install_is_idempotent_and_keeps_user_content(home):
    md = home / ".claude" / "CLAUDE.md"
    md.parent.mkdir(parents=True)
    md.write_text("# My rules\n\n- be brief\n", encoding="utf-8")
    inst.claude_global_install()
    inst.claude_global_install()
    text = md.read_text(encoding="utf-8")
    assert text.count("# nestiy (all projects)") == 1
    assert "- be brief" in text
    settings = json.loads((home / ".claude" / "settings.json").read_text(encoding="utf-8"))
    assert sum("autobuild" in g["hooks"][0]["command"] for g in settings["hooks"]["SessionStart"]) == 1
    assert (home / ".config" / "git" / "ignore").read_text().splitlines().count("nestiy-out/") == 1


def test_skill_registration_does_not_swallow_global_rules(home):
    inst.claude_global_install()
    md, skill = inst._claude_global_registration()
    inst._register_always_on_block(md, "  ", inst._skill_registration(skill))
    assert "# nestiy (all projects)" in md.read_text(encoding="utf-8")


def test_global_uninstall_removes_everything_it_added(home):
    md = home / ".claude" / "CLAUDE.md"
    md.parent.mkdir(parents=True)
    md.write_text("# My rules\n", encoding="utf-8")
    inst.claude_global_install()
    inst.claude_global_uninstall()
    assert md.read_text(encoding="utf-8").strip() == "# My rules"
    settings = json.loads((home / ".claude" / "settings.json").read_text(encoding="utf-8"))
    assert "hook-guard" not in json.dumps(settings)
    assert "nestiy-out/" not in (home / ".config" / "git" / "ignore").read_text()


def _run_autobuild(monkeypatch, payload, popen_calls):
    monkeypatch.setattr(sys, "stdin", io.TextIOWrapper(io.BytesIO(json.dumps(payload).encode())))
    monkeypatch.setattr(cli, "_spawn_detached", lambda argv, kw: popen_calls.append(((argv,), kw)))
    out = io.StringIO()
    monkeypatch.setattr(sys, "stdout", out)
    cli._run_hook_guard("autobuild")
    return out.getvalue()


def _git_repo(path: Path) -> Path:
    path.mkdir(parents=True)
    subprocess.run(["git", "init", "-q", str(path)], check=True)
    return path


def test_autobuild_starts_a_background_update_for_the_repo(tmp_path, monkeypatch):
    repo = _git_repo(tmp_path / "proj")
    (repo / "src").mkdir()
    calls: list = []
    text = _run_autobuild(monkeypatch, {"cwd": str(repo / "src")}, calls)
    assert len(calls) == 1
    args, kwargs = calls[0]
    assert "'update', " in args[0][2] and str(repo.resolve()) in args[0][2]
    assert kwargs["cwd"] == str(repo.resolve())
    assert "building a knowledge graph" in text
    # a second session within the lock window does not start another build
    _run_autobuild(monkeypatch, {"cwd": str(repo)}, calls)
    assert len(calls) == 1


def test_autobuild_skips_non_repos_and_opt_out(tmp_path, monkeypatch):
    plain = tmp_path / "plain"
    plain.mkdir()
    monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tmp_path))
    calls: list = []
    assert _run_autobuild(monkeypatch, {"cwd": str(plain)}, calls) == ""
    repo = _git_repo(tmp_path / "proj")
    monkeypatch.setenv("NESTIY_AUTOBUILD", "0")
    _run_autobuild(monkeypatch, {"cwd": str(repo)}, calls)
    assert calls == []


def test_invalid_settings_json_names_the_line(home, capsys):
    settings = home / ".claude" / "settings.json"
    settings.parent.mkdir(parents=True)
    settings.write_text('{\n  "a": 1,\n}\n', encoding="utf-8")
    with pytest.raises(SystemExit):
        inst.claude_global_install()
    err = capsys.readouterr().err
    assert "line 2" in err and "refusing to modify" in err
    assert settings.read_text(encoding="utf-8") == '{\n  "a": 1,\n}\n'
