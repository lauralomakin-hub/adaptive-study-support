# Technical decisions

This document records significant technical decisions, their motivations and any future changes.

## Initial technical decisions

| Decision             | Motivation                                      |
| -------------------- | ----------------------------------------------- |
| Modular architecture | Independent development, testing and debugging. |
| src layout           | Separate source code from project files.        |
| uv                   | Reproducible dependency management.             |
| Hatchling            | Build and install the Python package.           |
| Python 3.11 to 3.13  | Support different development environments.     |
| Pytest               | Automated functional and integration testing.   |
| Ruff                 | Consistent code quality and formatting.         |
| GitHub Actions       | Automated quality checks.                       |
| Version constraints  | Reduce unexpected compatibility issues.         |

These decisions are preliminary and should be reviewed collaboratively by the project group.
