"""Human-readable reports for deterministic ProofSmith plans."""

from __future__ import annotations

from .impact import ImpactPlan
from .models import ChangedFile


def _escape(value: str) -> str:
    """Escape the Markdown characters that can break a table cell."""
    return value.replace("\\", "\\\\").replace("|", "\\|").replace("\n", " ")


def format_plan_markdown(files: tuple[ChangedFile, ...], plan: ImpactPlan) -> str:
    """Render a stable Markdown summary suitable for CI step summaries."""
    lines = [
        "## ProofSmith change-surface plan",
        "",
        f"**Changed files:** {len(files)}  ",
        f"**Checks selected:** {len(plan.checks)}",
        "",
        "| Check | Why it runs |",
        "| --- | --- |",
    ]
    if plan.checks:
        for check in plan.checks:
            reasons = ", ".join(f"`{_escape(reason)}`" for reason in plan.reasons[check])
            lines.append(f"| `{_escape(check)}` | {reasons} |")
    else:
        lines.append("| _none_ | No registered check matches the changed files. |")
    lines.extend(
        [
            "",
            "### Changed files",
            "",
            "| File | Additions | Deletions |",
            "| --- | ---: | ---: |",
        ]
    )
    if files:
        lines.extend(
            f"| `{_escape(item.path)}` | {item.additions} | {item.deletions} |" for item in files
        )
    else:
        lines.append("| _none_ | 0 | 0 |")
    return "\n".join(lines) + "\n"
