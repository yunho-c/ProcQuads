# Contributing to ProcQuads

Thanks for considering a contribution!

## Dev setup

1. Create a virtual environment (e.g., `python -m venv .venv && source .venv/bin/activate`)
2. Install dev tools and dependencies: `pip install -e .[dev]`
3. Install pre-commit hooks: `pre-commit install`

## Common tasks

- Lint/format: `pre-commit run -a`
- Run tests: `pytest`
- Build sdist/wheel: `python -m build`

## Coding style

- Use type hints everywhere (`mypy` enforces typed defs).
- Keep lines <= 100 characters (`ruff` enforces).
- Follow the `src/` layout and keep public APIs small and clear.

