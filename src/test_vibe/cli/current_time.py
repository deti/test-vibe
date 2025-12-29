"""CLI command to print the current time."""

from datetime import datetime


def main() -> None:
    """Print the current time to stdout."""
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(current_time)  # noqa: T201


if __name__ == "__main__":  # pragma: no cover - CLI entry point
    main()
