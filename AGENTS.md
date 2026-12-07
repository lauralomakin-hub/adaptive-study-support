# Development guidelines

## Architecture

- Respect existing component boundaries.
- Keep responsibilities separated.
- Do not duplicate existing functionality.
- Do not introduce unnecessary abstractions.
- Keep orchestration separate from implementation.

## Testing

- Add tests for new functionality.
- Test components in isolation.
- Add integration tests for new interfaces.
- Never remove tests simply to make CI pass.
- Do not perform full model training in CI.

## Scope

- Implement only the requested functionality.
- Do not introduce unrelated architectural changes.
- Document significant architectural decisions.
- Ask before introducing major dependencies.

## Code quality

- Follow existing project conventions.
- Use type hints where appropriate.
- Use clear and descriptive names.
- Run linting, formatting checks and tests before submitting changes.

## Dependency management

- Use uv to manage project dependencies.
- Define supported version ranges in pyproject.toml.
- Keep uv.lock under version control.
- Do not upgrade dependencies without a clear reason.
- Verify compatibility before updating dependencies.
- Run the complete test suite after dependency changes.
