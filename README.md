# ProcQuads

ProcQuads is a modern Python package scaffold. Replace this text with a clear
one‑paragraph description of your project once you start building.

## Features

- Modern `pyproject.toml` with PEP 621 metadata
- `src/` layout and typed package (`py.typed`)
- CLI stub (`python -m procquads` or `procquads`)
- Ruff linting/formatting, MyPy type checking, pytest + coverage
- Pre-commit hooks and CI workflow

## Quickstart

- Create and activate a virtual environment
- Install dev dependencies: `pip install -e .[dev]`
- Run linters/formatters: `pre-commit run -a`
- Run tests: `pytest`
- Use the CLI: `python -m procquads --help`

## Versioning

The single source of truth for the version is `src/procquads/_version.py`,
managed by Hatch via `[tool.hatch.version]`.

## License

Update `pyproject.toml` license metadata to match your project.

