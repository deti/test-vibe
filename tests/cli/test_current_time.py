"""Tests for the current_time CLI command."""

import io
import os
import subprocess
import sys
from contextlib import redirect_stdout
from datetime import datetime
from pathlib import Path

import pytest

from test_vibe.cli.current_time import main


# Ensure the package can be imported from the src/ layout during tests
PROJECT_ROOT = Path(__file__).resolve().parents[2]
SRC_PATH = PROJECT_ROOT / "src"
if str(SRC_PATH) not in sys.path:
    sys.path.insert(0, str(SRC_PATH))


def test_current_time_main_function():
    """Test that the main function prints the current time."""
    # Capture stdout by temporarily redirecting it
    f = io.StringIO()
    with redirect_stdout(f):
        main()

    output = f.getvalue().strip()

    # Verify output format (YYYY-MM-DD HH:MM:SS)
    try:
        datetime.strptime(output, "%Y-%m-%d %H:%M:%S")
        is_valid_time = True
    except ValueError:
        is_valid_time = False

    assert is_valid_time, f"Output '{output}' is not in the expected time format"


def test_current_time_cli_module_execution():
    """Test running the CLI module directly."""
    env = os.environ.copy()
    env["PYTHONPATH"] = str(SRC_PATH)

    proc = subprocess.run(
        [sys.executable, "-m", "test_vibe.cli.current_time"],
        capture_output=True,
        text=True,
        env=env,
        check=True,
    )

    output = proc.stdout.strip()

    # Verify output format
    try:
        datetime.strptime(output, "%Y-%m-%d %H:%M:%S")
        is_valid_time = True
    except ValueError:
        is_valid_time = False

    assert proc.returncode == 0
    assert is_valid_time, f"Output '{output}' is not in the expected time format"


def test_current_time_script_entry_point():
    """Test that the script entry point works correctly."""
    # This test verifies the pyproject.toml script configuration
    # by testing the actual module execution
    env = os.environ.copy()
    env["PYTHONPATH"] = str(SRC_PATH)

    # Test the module path that would be used by the script
    proc = subprocess.run(
        [
            sys.executable,
            "-c",
            f"import sys; sys.path.insert(0, r'{SRC_PATH}'); "
            "from test_vibe.cli.current_time import main; main()",
        ],
        capture_output=True,
        text=True,
        env=env,
        check=True,
    )

    output = proc.stdout.strip()

    # Verify output format
    try:
        datetime.strptime(output, "%Y-%m-%d %H:%M:%S")
        is_valid_time = True
    except ValueError:
        is_valid_time = False

    assert proc.returncode == 0
    assert is_valid_time, f"Output '{output}' is not in the expected time format"
