"""Tests for the hello_world CLI command."""

import io
import os
import subprocess
import sys
from contextlib import redirect_stdout
from pathlib import Path

import pytest

from test_vibe.cli.hello_world import main


# Ensure the package can be imported from the src/ layout during tests
PROJECT_ROOT = Path(__file__).resolve().parents[2]
SRC_PATH = PROJECT_ROOT / "src"
if str(SRC_PATH) not in sys.path:
    sys.path.insert(0, str(SRC_PATH))


def test_hello_world_main_function():
    """Test that the main function prints hello world."""
    # Capture stdout by temporarily redirecting it
    f = io.StringIO()
    with redirect_stdout(f):
        main()

    output = f.getvalue().strip()

    # Verify output
    assert output == "hello world"


def test_hello_world_cli_module_execution():
    """Test running the CLI module directly."""
    env = os.environ.copy()
    env["PYTHONPATH"] = str(SRC_PATH)

    proc = subprocess.run(
        [sys.executable, "-m", "test_vibe.cli.hello_world"],
        capture_output=True,
        text=True,
        env=env,
        check=True,
    )

    assert proc.returncode == 0
    assert proc.stdout.strip() == "hello world"


def test_hello_world_script_entry_point():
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
            "from test_vibe.cli.hello_world import main; main()",
        ],
        capture_output=True,
        text=True,
        env=env,
        check=True,
    )

    assert proc.returncode == 0
    assert proc.stdout.strip() == "hello world"
