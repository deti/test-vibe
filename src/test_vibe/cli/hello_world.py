"""CLI command to print hello world."""


def main() -> None:
    """Print hello world to stdout."""
    print("hello world")  # noqa: T201


if __name__ == "__main__":  # pragma: no cover - CLI entry point
    main()
