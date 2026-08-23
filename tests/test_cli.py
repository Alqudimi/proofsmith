from __future__ import annotations

import json
from pathlib import Path

from proofsmith.cli import main


def _input(path: Path) -> None:
    path.write_text(
        json.dumps(
            {
                "revision": "test-rev",
                "changed_files": [{"path": "src/app.py", "additions": 1, "deletions": 0}],
                "checks": [
                    {
                        "check_id": "unit",
                        "title": "Unit tests",
                        "status": "pass",
                        "summary": "one passed",
                        "evidence": ["pytest:1 passed"],
                    }
                ],
            }
        )
    )


def test_plan_command(capsys, tmp_path: Path) -> None:
    source = tmp_path / "input.json"
    _input(source)
    assert main(["plan", str(source)]) == 0
    assert '"unit"' in capsys.readouterr().out


def test_bundle_and_verify_commands(capsys, tmp_path: Path) -> None:
    source = tmp_path / "input.json"
    output = tmp_path / "bundles"
    _input(source)
    assert main(["bundle", str(source), "--output", str(output)]) == 0
    bundle = next(output.glob("*.json"))
    assert main(["verify", str(bundle)]) == 0
    assert "chain verified" in capsys.readouterr().out


def test_scan_markdown_output_is_step_summary_ready(capsys, tmp_path: Path) -> None:
    source = tmp_path / "diff.numstat"
    tab, newline = chr(9), chr(10)
    source.write_text(f"2{tab}1{tab}src/app.py{newline}1{tab}0{tab}docs/guide.md{newline}")

    assert main(["scan", str(source), "--format", "markdown"]) == 0

    output = capsys.readouterr().out
    assert output.startswith("## ProofSmith change-surface plan" + chr(10))
    assert "| `unit` |" in output
    assert "| `docs-links` |" in output
    assert "| `src/app.py` | 2 | 1 |" in output


def test_invalid_command_input_returns_actionable_error(capsys, tmp_path: Path) -> None:
    source = tmp_path / "broken.json"
    source.write_text("not-json")
    assert main(["plan", str(source)]) == 2
    assert "proofsmith:" in capsys.readouterr().err
