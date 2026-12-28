"""サンプルを実行し、出力を確認する。"""

import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run(path, capsys):
    runpy.run_path(str(ROOT / path))
    return capsys.readouterr().out.splitlines()


def test_hello_world(capsys):
    assert run("HelloWorld.py", capsys) == ["Hello world!"]


def test_fizzbuzz(capsys):
    lines = run("cursor/FizzBuzz.py", capsys)
    assert len(lines) == 100
    assert lines[:5] == ["1", "2", "Fizz", "4", "Buzz"]
    assert [i for i, line in enumerate(lines, 1) if line == "FizzBuzz"] == [15, 30, 45, 60, 75, 90]
