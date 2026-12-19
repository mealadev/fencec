"""Allow running via `python -m fencec`."""

from .cli import main

if __name__ == "__main__":
    raise SystemExit(main())
