"""Tests for the anybody CLI command."""

import io
import os
import subprocess
import sys
from contextlib import redirect_stdout
from pathlib import Path

from test_vibe.cli.anybody import main


# Ensure the package can be imported from the src/ layout during tests
PROJECT_ROOT = Path(__file__).resolve().parents[2]
SRC_PATH = PROJECT_ROOT / "src"
if str(SRC_PATH) not in sys.path:
    sys.path.insert(0, str(SRC_PATH))


def test_anybody_main_function():
    """Test that the main function prints the expected message."""
    f = io.StringIO()
    with redirect_stdout(f):
        main()

    output = f.getvalue().strip()
    assert output == "Is there anybody there?"


def test_anybody_cli_module_execution():
    """Test running the CLI module directly."""
    env = os.environ.copy()
    env["PYTHONPATH"] = str(SRC_PATH)

    proc = subprocess.run(
        [sys.executable, "-m", "test_vibe.cli.anybody"],
        capture_output=True,
        text=True,
        env=env,
        check=True,
    )

    assert proc.returncode == 0
    assert proc.stdout.strip() == "Is there anybody there?"
