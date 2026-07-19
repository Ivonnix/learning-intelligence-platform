# Contributing Guidelines

Thank you for your interest in contributing to the Learning Intelligence Platform! We welcome and appreciate contributions of all kinds, including bug reports, feature suggestions, documentation updates, and pull requests.

## Getting Started

1. **Fork and Clone**: Fork the repository and clone it to your local machine.
2. **Setup Workspace**: Ensure your local workspace respects the rules in `.editorconfig`.
3. **Run Checks**: Before making changes, make sure you understand the architecture of the relevant modules located in the `docs/` directory.

## Branching Strategy

We follow a structured branching model:
- `main`: Production-ready code.
- `develop`: Main development branch where features are integrated.
- Feature branches: Created from `develop` using the format `feature/<issue-number>-<short-description>`.
- Bugfix branches: Created from `develop` using the format `bugfix/<issue-number>-<short-description>`.

## Commit Message Guidelines

We enforce the **Conventional Commits** specification:
- **feat**: A new feature for the user, not a new feature for build script.
- **fix**: A bug fix for the user, not a fix to a build script.
- **docs**: Changes to the documentation.
- **style**: Formatting, missing semi colons, etc; no production code change.
- **refactor**: Refactoring production code, e.g. renaming a variable.
- **test**: Adding missing tests, refactoring tests; no production code change.
- **chore**: Updating grunt tasks etc; no production code change.

Example:
```text
feat(auth): add OAuth2 login flow

Closes #123
```

## Pull Request Process

1. Open a pull request against the `develop` branch.
2. Provide a clear, descriptive title and complete the PR template.
3. Ensure all automated checks (build, lint, tests) pass.
4. Obtain at least one code review approval from an Implementation Engineer or Maintainer.
