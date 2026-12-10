from envdiff import compare, parse_env
from envdiff.cli import main


def test_parse_basic():
    text = """
# comment
A=1
export B="two words"
C='x'
D=val # trailing
E=
"""
    assert parse_env(text) == {"A": "1", "B": "two words", "C": "x", "D": "val", "E": ""}


def test_compare():
    d = compare({"A": "", "B": ""}, {"B": "", "C": "1"})
    assert d.missing == ["A"]
    assert d.extra == ["C"]
    assert d.empty == ["B"]
    assert not d.ok


def test_cli_ok(tmp_path, capsys):
    ref = tmp_path / ".env.example"
    env = tmp_path / ".env"
    ref.write_text("A=\nB=\n")
    env.write_text("A=1\nB=2\n")
    assert main([str(ref), str(env)]) == 0
    assert "OK" in capsys.readouterr().out


def test_cli_missing(tmp_path):
    ref = tmp_path / ".env.example"
    env = tmp_path / ".env"
    ref.write_text("A=\nB=\n")
    env.write_text("A=1\n")
    assert main([str(ref), str(env)]) == 1


def test_cli_file_not_found(tmp_path):
    assert main([str(tmp_path / "nope"), str(tmp_path / "nope2")]) == 2
