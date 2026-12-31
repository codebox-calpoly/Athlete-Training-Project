import subprocess
import sys


def test_cli_help() -> None:
    result = subprocess.run(
        [sys.executable, "-m", "cv_core.cli", "--help"],
        capture_output=True,
        check=True,
        text=True,
    )

    assert "Athlete Training computer vision tools." in result.stdout
