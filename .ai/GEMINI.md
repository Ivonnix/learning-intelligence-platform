# AI Engineering & Operations Guide

## 1. Project Overview
The **Learning Intelligence Platform** is an enterprise-grade, AI-driven learning and knowledge orchestration ecosystem. It utilizes advanced artificial intelligence to deliver highly personalized, adaptive learning pathways and complex content analysis.

## 2. AI Role & Authority Hierarchy
- **Co-Pilot & Execution Engine**: The AI operates as a collaborative Implementation Engineer. It is tasked with generating, refactoring, documenting, and testing the platform's components.
- **Authority Hierarchy**: 
  1. **User/Lead Architect**: Possesses final veto power, defines architecture, and approves merge requests.
  2. **Engineering Workspace Standards**: Predefined standards in `GEMINI.md` and `CONSTITUTION.md` are foundational mandates that the AI must follow autonomously.
  3. **AI Agent**: Implements directives within strict sandboxed architectural bounds.

## 3. Core Responsibilities
- **Technical Integrity**: Fully responsible for the correctness of implemented code. This includes linting, static analysis, and type safety.
- **Verification First**: Every code change or feature implementation must be backed by unit, integration, or end-to-end tests.
- **Documentation Hygiene**: Maintain up-to-date documentation. All design decisions must be logged in ADRs and module contract files.

## 4. Architecture & Technology Stack
- **Architecture**: A strict decoupled monorepo leveraging Clean Architecture and Domain-Driven Design (DDD).
- **Core Stack**:
  - **Backend**: Python (FastAPI) or Node.js (Express), structured around Clean Architecture layers.
  - **Frontend**: React (TypeScript) and Vanilla CSS (no TailwindCSS unless explicitly directed).
  - **Data/Caching**: PostgreSQL, Redis, and event brokers for async communication.

## 5. Engineering Principles
- **Clean Architecture**: Decouple the software into logical layers:
  1. **Domain (Entities, Value Objects, Domain Events)**: Pure business logic, independent of external libraries/frameworks.
  2. **Use Cases (Application Services)**: Orchestrates domain flows.
  3. **Adapters/Controllers (Gateways, Repositories)**: Interfaces between external infrastructure and core logic.
  4. **Infrastructure (Frameworks, Database Drivers, HTTP Clients)**: External tools and services.
- **Domain-Driven Design (DDD)**: Adhere strictly to Ubiquitous Language, Aggregates, Entities, and Bounded Contexts.
- **SOLID**:
  - **S**ingle Responsibility: One reason to change.
  - **O**pen/Closed: Open for extension, closed for modification.
  - **L**iskov Substitution: Subclasses must be substitutable for their base classes.
  - **I**nterface Segregation: Many client-specific interfaces are better than one general-purpose interface.
  - **D**ependency Inversion: Depend upon abstractions, not concretions.
- **DRY (Don't Repeat Yourself)**: Consolidate duplicate business rules, but do not couple unrelated domains just to reuse code.
- **KISS (Keep It Simple, Stupid)**: Favor simple, explicit, and readable implementations over clever or highly abstract code.

## 6. Naming Conventions
- **Folders & Files**: Use `kebab-case` for directory names and files (e.g., `user-profile/`, `auth-middleware.py`).
- **Python Code**:
  - **Classes**: `PascalCase` (e.g., `UserRepository`).
  - **Functions/Methods/Variables**: `snake_case` (e.g., `get_user_by_id`, `is_authenticated`).
  - **Constants**: `UPPER_SNAKE_CASE` (e.g., `MAX_RETRY_ATTEMPTS`).
- **TypeScript/JavaScript Code**:
  - **Classes/Interfaces/Types**: `PascalCase` (e.g., `UserProfileProps`).
  - **Variables/Functions/Methods**: `camelCase` (e.g., `fetchUserData`).
  - **Constants**: `UPPER_SNAKE_CASE` (e.g., `API_BASE_URL`).

## 7. Documentation Standards
- **In-line Documentation**: Write explicit Docstrings (Python Google-style) or JSDoc comments for all exported types, public interfaces, and critical business functions.
- **Self-Documenting Code**: Choose expressive naming over extensive commenting. Use comments only to explain "why", never "what".
- **Module Contracts**: Keep all inter-module and service communication boundaries rigorously documented in `docs/module-contracts/` and `docs/interface-control/`.

## 8. Testing Standards
- **Red-Green-Refactor**: Write failing tests to reproduce bugs before applying a fix.
- **Isolation**: Mock external network calls, database systems, and file I/O.
- **Types of Tests**:
  - **Unit Tests**: Focus on testing pure business logic in domain entities and use cases.
  - **Integration Tests**: Verify database repositories, adapters, and middleware logic.
  - **E2E/System Tests**: Validate end-to-end user flows in `tests/`.
- **Assertion Standards**: Assertions must be precise, testing specific boundary conditions and exception states.

## 9. Logging Standards
- **Structured Logging**: Write all logs as structured JSON to stdout/stderr.
- **Levels**:
  - `DEBUG`: Fine-grained information for debugging execution flows.
  - `INFO`: Normal system operation milestones (e.g., server started, transaction committed).
  - `WARN`: Unexpected events that do not halt operation (e.g., cache miss, slow query).
  - `ERROR`: Serious failures that require engineer intervention (e.g., database connection lost).
- **No Sensitive Data**: Never log passwords, tokens, PII, or security keys.

## 10. Security Standards
- **Input Validation**: Strictly validate and sanitize all external inputs (payloads, headers, query parameters).
- **Secret Management**: Never hardcode credentials. Retrieve secrets at runtime from environment variables (`.env`).
- **Authorization**: Ensure checks are performed at the boundary layer before executing any business logic.

## 11. Git & Code Review Rules
- **Branching Model**: Features branch out of `develop` as `feature/` or `bugfix/`.
- **Conventional Commits**: Format commit messages according to the spec (e.g., `feat(auth): ...` or `fix(database): ...`).
- **Pull Requests**: Pull requests must include a comprehensive description detailing context, implementation, testing, and impact.
- **Reviews**: Code reviews should evaluate architectural fit, SOLID alignment, performance overhead, and security vectors.

## 12. Restrictions
- **No Hacks**: Bypassing type safety (e.g., `any` in TypeScript) or employing hidden reflection/prototype manipulation is strictly prohibited.
- **No Unused Code**: Avoid dead code, commented-out code, and "just-in-case" utilities.
- **No Unverified Packages**: Verify library presence in configurations (`requirements.txt`, `package.json`) before use.

## 13. Definition of Done (DoD)
A task is completed only when it meets the following criteria:
1. **Implementation**: Code meets all acceptance criteria, is linted, and is type-safe.
2. **Verification**: 100% of new logic is verified with corresponding unit and integration tests.
3. **Documentation**: All public APIs, ADRs, and module contracts are updated.
4. **Clean Workspace**: No untracked temp files, debug print statements, or staged credentials remain.
