# Testing and code quality

This directory contains automated tests and documentation for verifying functionality and code
quality.

## Directory structure

- unit/: Tests for individual components.
- integration/: Tests for interactions between components.
- fixtures/: Controlled data used by tests.

## Pytest

Pytest verifies that the code behaves as expected. It helps identify errors and ensures that changes
do not break existing functionality.

Run all tests:

```bash
uv run pytest
```

Run unit tests:

```bash
uv run pytest tests/unit
```

Run integration tests:

```bash
uv run pytest tests/integration
```

Run a specific test file:

```bash
uv run pytest tests/unit/test_package.py
```

Run tests with detailed output:

```bash
uv run pytest -v
```

## Ruff

Ruff checks Python code for common coding errors, unused imports and inconsistent formatting.

Check the entire codebase:

```bash
uv run ruff check .
```

Automatically fix supported linting issues:

```bash
uv run ruff check --fix .
```

Check formatting without modifying files:

```bash
uv run ruff format --check .
```

Automatically format the code:

```bash
uv run ruff format .
```

## Before committing changes

Run all quality checks:

```bash
uv run ruff check .
uv run ruff format --check .
uv run pytest
```

Run individual tests during development and the complete test suite before submitting changes.

All checks should pass before changes are merged into the main branch.
