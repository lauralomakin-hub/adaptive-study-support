# Architecture principles

## Separation of concerns

Each module should have a clearly defined responsibility.

Data loading, preprocessing, model architecture, training, inference and evaluation should be
separated.

## Testability

Each component should be testable in isolation.

Integration tests should verify that components work together.

Model evaluation should be handled separately from functional software testing.

## Reproducibility

Dependencies, configurations and experiment results should be documented and versioned where
appropriate.

## Replaceability

Models and other components should be replaceable without requiring unnecessary changes to the rest
of the system.

## Incremental development

The architecture should evolve alongside the project requirements and course content.

New abstractions should only be introduced when they serve an actual purpose.

## Continuous integration

Linting, formatting checks and automated tests should run before code is merged into the main
branch.
