"""Tests for the hello_world CLI command."""

import io
import os
import subprocess
import sys
from contextlib import redirect_stdout
from pathlib import Path

from test_vibe.cli.hello_world import main


PROJECT_ROOT = Path(__file__).resolve().parents[2]
SRC_PATH = PROJECT_ROOT / "src"
if str(SRC_PATH) not in sys.path:
    sys.path.insert(0, str(SRC_PATH))


def test_hello_world_main_function():
    """Test that the main function prints 'Hello world'."""
    f = io.StringIO()
    with redirect_stdout(f):
        main()

    assert f.getvalue().strip() == "Hello world"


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
    assert proc.stdout.strip() == "Hello world"
