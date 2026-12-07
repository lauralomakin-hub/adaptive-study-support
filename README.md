# Adaptive Study Support

## Project overview

Adaptive Study Support is a deep learning course project exploring how machine learning can provide
individualized support throughout the learning process.

The aim is to help students:

- Understand what they need to do.
- Understand the subject matter during learning.
- Successfully complete their study activities.

The project is inspired by special education and occupational therapy, with a focus on individual
learning needs, cognitive load, executive functions and knowledge progression.

The aim is not only to create suitable conditions for studying, but also to support the learning
process itself.

The initial course project focuses on developing, training and evaluating a neural network that
supports a specific part of the learning process.

For a detailed description of the project vision, learning process, potential machine learning
components and project scope, see the [Project proposal](docs/project_proposal.md).

## Project status

The modular project structure, development environment, testing framework and code quality tools
have been established.

Local quality checks have been verified with Python 3.13 on Windows.

The next development phase will focus on defining the machine learning task, identifying suitable
data and developing an initial model.

## Architecture

The project follows a modular architecture to support independent development, testing, debugging
and reproducible machine learning experiments.

Each component has a defined responsibility and should be possible to test independently.

## Project structure

| Directory                          | Purpose                                   |
| ---------------------------------- | ----------------------------------------- |
| `src/study_support/`               | Main source code                          |
| `src/study_support/schemas/`       | Data contracts and validation             |
| `src/study_support/data/`          | Data loading and dataset management       |
| `src/study_support/preprocessing/` | Data transformations                      |
| `src/study_support/models/`        | Model architectures                       |
| `src/study_support/training/`      | Model training and optimization           |
| `src/study_support/inference/`     | Predictions using trained models          |
| `src/study_support/evaluation/`    | Model evaluation and comparison           |
| `src/study_support/pipeline/`      | Coordination of components                |
| `data/raw/`                        | Original datasets                         |
| `data/processed/`                  | Processed datasets                        |
| `tests/`                           | Automated tests                           |
| `tests/unit/`                      | Tests for individual components           |
| `tests/integration/`               | Tests for interactions between components |
| `tests/fixtures/`                  | Controlled test data                      |
| `configs/`                         | Configuration files                       |
| `notebooks/`                       | Exploration and prototyping               |
| `experiments/`                     | Experiment documentation and results      |
| `artifacts/`                       | Generated model artifacts                 |
| `docs/`                            | Project documentation                     |

## Development environment

### Requirements

- Python 3.11, 3.12 or 3.13
- uv
- Git

## Development tools

### uv

uv manages the Python environment and project dependencies.

Synchronize the development environment using the locked dependency versions:

```bash
uv sync --locked
```

### Pytest

Pytest is used to verify that individual components and complete workflows behave as expected.

### Ruff

Ruff is used to identify coding errors, check code quality and maintain consistent Python
formatting.

Detailed instructions for both tools are available in [Testing and code quality](tests/README.md).

### Prettier

Prettier is used to maintain consistent Markdown formatting and readable project documentation.

The formatting rules are defined in `.prettierrc.yaml`. Files and directories excluded from
formatting are defined in `.prettierignore`.

Format all Markdown files:

```bash
npx prettier@3.10.2 --write "**/*.md"
```

Check formatting without modifying files:

```bash
npx prettier@3.10.2 --check "**/*.md"
```

The command line version requires Node.js and npm. Prettier can also be used through the VS Code
extension.

Documentation: https://prettier.io/docs/

### GitHub Actions

GitHub Actions automatically runs linting, formatting checks and automated tests on pushes to main
and pull requests targeting main.

The workflow checks compatibility with Python 3.11, 3.12 and 3.13.

### Before committing changes

Run the following quality checks:

```bash
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked pytest
```

All checks should pass before changes are merged into the main branch.

## Development workflow

1. Define the scope of the task.
2. Create a separate branch.
3. Identify the component responsibilities and interfaces.
4. Write tests and implement functionality.
5. Run the relevant component tests.
6. Run the complete test suite and quality checks.
7. Commit the changes.
8. Create a pull request.
9. Review changes before merging into main.

Keep changes focused on the task being implemented. Avoid unrelated changes to other components.

Discuss significant architectural changes with the group before implementation.

## Reproducibility

Project dependencies are managed using uv.

The pyproject.toml and uv.lock files are versioned to ensure consistent development environments.

Configurations, dataset versions and experimental results should be documented to support
reproducibility.

## Documentation

- [Project proposal](docs/project_underlag.md)
- [Architecture](docs/architecture.md)
- [Technical decisions](docs/decisions.md)
- [Testing and code quality](tests/README.md)
- [AI development guidelines](AGENTS.md)
