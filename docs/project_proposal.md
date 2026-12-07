# Adaptive Study Support: Project proposal

The initial project vision and research question are described in the main [README](../README.md).

This document will be used to develop the project scope, problem formulation and machine learning
requirements as the project progresses.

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

## The learning process

The project vision includes three stages of learning.

### 1. Understanding and orientation

- What am I supposed to learn?
- Why is it relevant?
- What do I need to know beforehand?
- How does this relate to what I already know?

### 2. Learning and understanding

- How do I move forward?
- What is it that I do not understand?
- Do I need a different explanation?
- Would repetition or a practical exercise help?
- How can I approach the task differently?

### 3. Completion and consolidation

- Have I achieved the learning objective?
- What have I actually learned?
- Is there anything I need to revisit?
- Am I ready to move forward?

The long-term vision is to continuously adapt support based on the student's progression and
feedback.

## Potential machine learning components

| Component                       | Purpose                                                                |
| ------------------------------- | ---------------------------------------------------------------------- |
| Knowledge analysis              | Identify prerequisite knowledge needed for the next learning activity. |
| Knowledge tracing               | Estimate understanding based on previous exercises and responses.      |
| Learning barrier identification | Identify possible reasons why a student is struggling to progress.     |
| Support recommendation          | Recommend an appropriate pedagogical intervention.                     |
| Adaptive progression            | Adapt the next learning activity based on student progress.            |

## Example use case

A student is studying backpropagation and expresses difficulty understanding how neural network
weights are updated.

Several different learning barriers may be involved:

- The student does not understand derivatives.
- The student understands derivatives but not the chain rule.
- The student understands the mathematics but not its connection to neural networks.
- The student understands the theory but struggles with the PyTorch implementation.
- The student understands the subject but struggles to structure and complete the task.

Although these situations may all be experienced as being stuck, they require different types of
support.

The system could ask follow-up questions, recommend a targeted exercise or provide an alternative
explanation.

Student feedback could then help determine the next appropriate learning activity.

## Research question

How can an AI-based study support system identify possible barriers in the learning process and
adapt pedagogical support to facilitate understanding, knowledge progression and completion of study
activities?

## Initial project scope

The initial course project will focus on developing, training and evaluating a neural network that
supports a specific part of the learning process.

One potential approach is to identify possible learning barriers and recommend an appropriate type
of pedagogical support.

The initial project should investigate:

- What information does the model need?
- What should the model predict?
- What training data is available or can be created?
- Which neural network architecture is suitable?
- How can model performance be evaluated?
- How can the model's limitations be identified?

The exact machine learning task will be selected collaboratively based on feasibility, available
data and course requirements.

Comprehensive knowledge mapping, individual student assessments and implementation of a complete
learning support platform are outside the initial project scope.

The system is not intended to diagnose students.
