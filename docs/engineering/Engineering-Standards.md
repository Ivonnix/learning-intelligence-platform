# Engineering Standards

This document establishes the official engineering standards, development workflows, quality gates, and code conventions for the Learning Intelligence Platform. All developers and AI agents must strictly adhere to these practices.

## 1. Folder Structure

We organize codebases as structured monorepos. Each service inside `backend/` and `frontend/` must maintain separation of concerns following Clean Architecture and Domain-Driven Design (DDD).

### Backend Clean Architecture Folder Layout
```text
backend/app/
├── config/             # Environment, application settings & constants
├── core/               # App-wide abstractions, utilities, and security primitives
├── database/           # DB engine setups, sessions, migrations & seeders
├── middleware/         # App-wide request interceptors (auth, CORS, logging)
├── orchestrator/       # Domain event routers, saga pattern or command buses
├── modules/            # Domain-Driven Bounded Contexts
│   └── [module-name]/  # A distinct business sub-domain (e.g., auth, courses)
│       ├── domain/     # Pure entities, value objects, exceptions, and domain events
│       ├── usecases/   # Application orchestrators & use-case interactor business flows
│       ├── adapters/   # Interface adapters (controllers, serializers, presentational mappers)
│       └── infra/      # Framework specifics (HTTP routes, DB entity schemas, third-party adapters)
├── repositories/       # Shared database gateways / repository interfaces
├── services/           # Shared domain-independent operations (e.g., mailer, payment clients)
├── schemas/            # Cross-cutting validation or serialization schemas
├── shared/             # Generic helper libraries, string tools, time utilities
└── tests/              # Multi-tiered automated tests matching app/ structure
```

---

## 2. Python Style & Conventions

- **PEP 8 Compliance**: Enforce PEP 8 style formatting via `black` and linting via `ruff` or `flake8`.
- **Type Hinting**: All Python classes, function parameters, and return signatures must be explicitly typed using standard library `typing` hints. Bypassing types using `Any` is prohibited.
- **Imports**: Organize imports in three blocks separated by an empty line:
  1. Standard library imports.
  2. Third-party library imports.
  3. Local application/module imports.
  Format imports cleanly using `isort` configurations.

---

## 3. Naming Conventions

| Component | Standard | Example |
| --------- | -------- | ------- |
| **Directories/Folders** | `kebab-case` | `user-authentication` |
| **Files** | `kebab-case` | `token-validator.py` |
| **Classes / Types** | `PascalCase` | `UserSessionRepository` |
| **Functions / Methods** | `snake_case` | `create_new_session` |
| **Variables / Parameters** | `snake_case` | `session_token` |
| **Constants** | `UPPER_SNAKE_CASE` | `SESSION_EXPIRATION_SECONDS` |
| **Interfaces / Abstract Classes** | Prefixed with `I` (TypeScript) or named `Base[Name]` (Python) | `IUserRepository`, `BaseUserRepository` |

---

## 4. Documentation Standards

- **Python Docstrings**: Every module, class, and public function must have Google-style Docstrings.
  ```python
  def calculate_adaptive_score(raw_score: float, difficulty_multiplier: float) -> float:
      """Calculates an adaptive learning score based on material difficulty.

      Args:
          raw_score: The base percentage score obtained by the user.
          difficulty_multiplier: The weight of the course difficulty.

      Returns:
          A calculated float representing the finalized adaptive score.

      Raises:
          ValueError: If difficulty_multiplier is negative.
          """
  ```
- **Self-Documenting Principle**: Design highly readable code. Use comments exclusively to explain "why" a certain design path was chosen, never "what" the line of code is doing.

---

## 5. Logging Standards

- **Structured Output**: Output all production logs to `stdout`/`stderr` as structured JSON payloads.
- **Log Levels**:
  - `DEBUG`: Local development insights, variable states, database execution queries.
  - `INFO`: Business state transitions (e.g., `User registration completed.`).
  - `WARNING`: Recoverable issues (e.g., `Third-party payment connection timeout. Retrying...`).
  - `ERROR`: System faults requiring attention (e.g., `PostgreSQL connection pool exhausted.`).
- **Safety**: Do not log sensitive variables, including credentials, keys, passwords, or PII.

---

## 6. Error Handling

- **Never Swallow Errors**: Avoid bare `except:` blocks. Always catch specific exceptions.
- **Domain Exceptions**: Translate raw infrastructure errors (e.g., DB drivers, HTTP client errors) into structured, high-level domain exceptions (e.g., `EntityNotFoundException`) before presenting them to application use cases.
- **Explicit Failures**: Always return descriptive error responses or raise explicit exceptions instead of returning `None` or arbitrary magic strings.

---

## 7. Testing Standards

- **The Test Pyramid**: Maintain a balance of unit tests (70%), integration/component tests (20%), and E2E system tests (10%).
- **Isolation**: Unit tests must not access databases, network connections, or file systems. Mock all outward-facing boundary layers.
- **Assertion Granularity**: Each test must verify a single logical behavior or boundary constraint. Avoid sprawling test cases that assert many unrelated states.
- **Coverage**: Ensure all domain logic and application use cases achieve 100% path coverage.

---

## 8. Git & Workflow Standards

- **Branch Naming**: Format branches using logical prefixes:
  - `feature/[issue-id]-description`
  - `bugfix/[issue-id]-description`
  - `hotfix/description`
- **Conventional Commits**: Format commit titles strictly:
  - `<type>(<scope>): <short description>`
  - Supported types: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`.
- **Atomic Commits**: Ensure commits are small, isolated, and address single topics.

---

## 9. Code Reviews

- **No Self-Merges**: All PRs must receive at least one technical review and approval from a designated code owner.
- **Evaluation Criteria**: Reviewers must assess:
  - Clean Architecture & dependency flow alignment.
  - Test coverage adequacy.
  - Adherence to naming conventions and folder schemas.
  - Security, performance overheads, and code duplication.

---

## 10. CI/CD Standards

- **Validation Gates**: Every PR trigger must run automated tests, linting scans, static analysis, and type-checks.
- **Immutability**: Compile container images (e.g., Docker) once during build steps and promote them through environments (staging, production) without rebuilding.
- **Blue-Green Deployments**: Releases must support zero-downtime deployment strategies.

---

## 11. Performance Standards

- **Complexity Bounds**: Avoid quadratic time complexity operations ($O(n^2)$) on unbounded data streams.
- **Connection Pools**: Maintain reuse of database and client connections. Avoid instantiating new connections per request.
- **Caching Strategist**: Leverage low-latency caching (Redis) for data patterns that are highly accessed but rarely changed.

---

## 12. Security Standards

- **Defense in Depth**: Authenticate and authorize at every boundary layer. Never assume internal communications are secure.
- **Parameterized Queries**: Never construct raw SQL strings. Always use parameterized inputs or ORMs to prevent SQL injection.
- **Vulnerability Scanning**: Automatically scan project dependencies for vulnerabilities as part of CI/CD validations.
