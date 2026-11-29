import os
from pathlib import Path

WORKFLOW = Path(
    os.environ.get(
        "CI_WORKFLOW_PATH",
        Path(__file__).parents[2] / ".github" / "workflows" / "ci.yml",
    )
)


def test_ci_uses_runner_compatible_with_pinned_python() -> None:
    workflow = WORKFLOW.read_text(encoding="utf-8")

    assert "ubuntu-latest" not in workflow
    assert workflow.count("runs-on: ubuntu-24.04") == 3
