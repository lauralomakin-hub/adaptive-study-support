# Model artifacts

Contains files generated during preprocessing and model training, such as trained model weights,
checkpoints and fitted preprocessing components.

These files can be reused during inference and evaluation without repeating the training process.

## Purpose

Store generated artifacts from model training and preprocessing.

## Examples

- Trained model weights
- Model checkpoints
- Fitted preprocessing components
- Model metadata

## Principles

- Track the origin and version of each artifact.
- Maintain compatibility with inference.
- Avoid committing large binary files to Git.
- Document how artifacts can be reproduced.
