# Architecture Constitution

## 1. Vision
To establish an industry-leading, highly cognitive, and adaptive learning and knowledge orchestration ecosystem. The platform will set a benchmark for secure, modular, and AI-enabled software systems, driving personalized education at scale.

## 2. Mission
To deliver a high-performance, fault-tolerant, and secure platform that seamlessly orchestrates learning content, user data, and advanced artificial intelligence integrations. We empower engineers and AI co-pilots to build, verify, and scale autonomous capabilities under a robust, transparent, and deterministic governance framework.

## 3. Architecture Principles
- **Decoupled Monorepo Structure**: Ensure physical separation of frontend, backend, tools, and scripts. Prevent cross-layer leaks.
- **Clean Architecture Hierarchy**: Define strict directional dependency flow. Innermost layers (Domain) must have zero awareness of outer layers (Infrastructure).
- **Service & Module Modularity**: Services and modules must communicate through clearly defined, version-controlled module contracts and interface control documents.
- **Single Source of Truth**: Databases and state machines must possess clear boundaries, single ownership per module, and zero raw cross-database joins.

## 4. Engineering Principles
- **Design for Failure**: Assume hardware, third-party APIs, and networks will fail. Implement circuit breakers, retries with exponential backoff, and graceful degradations.
- **Automation First**: Every build, lint check, type verification, and test deployment must be fully automated in CI/CD pipelines.
- **Red-Green-Refactor**: No production code is modified without writing a corresponding automated test.

## 5. AI Principles
- **Deterministic Copilotry**: AI implementation agents must strictly operate as deterministic tools bound by the rules defined in `.ai/GEMINI.md` and this Constitution.
- **Exhaustive Verification**: The AI is fully responsible for verifying any code it generates. An implementation without 100% automated test coverage of its code paths is incomplete.
- **No Invisible Hacks**: No suppressing type systems, hiding complex workarounds in annotations, or bypassing core safety and sanitization frameworks.

## 6. Coding Principles
- **SOLID Design Patterns**: Adhere to Single Responsibility, Open/Closed, Liskov Substitution, Interface Segregation, and Dependency Inversion.
- **KISS (Keep It Simple, Stupid)**: Write explicit, self-documenting code. Favor clear, linear code flows over obscure language constructs or optimizations that have not been empirically justified.
- **DRY (Don't Repeat Yourself)**: Avoid duplicating core business rules. Abstract shared logic into clean library functions, keeping domain boundary integrity intact.

## 7. Security Principles
- **Zero Trust**: Validate and sanitize all inputs at every API boundary. Treat all incoming payloads as untrusted.
- **Secure Secret Storage**: Never hardcode credentials, API keys, or certificates. Manage environment configurations securely through verified environment configurations.
- **Least Privilege Access**: Ensure system permissions, API clients, and database users operate under the absolute minimum privilege required to perform their duties.

## 8. Scalability Principles
- **Stateless Services**: Design all backend application servers to be stateless, facilitating horizontal scaling.
- **Asynchronous Communication**: Leverage event-driven queues for heavy computation or long-running operations.
- **Caching & Replication**: Optimize data retrieval using caching layers (Redis) and database replica strategies, preventing bottlenecks.

## 9. Documentation Principles
- **Living Documentation**: Ensure all design changes, architectural decision logs, and inter-module contracts are kept in version control alongside the source code.
- **Ubiquitous Language**: Keep terminologies consistent across codebase comments, documentation, and the business domain definitions.
- **Self-Documenting Code**: Prefer expressive variable, class, and method names that speak for themselves over lengthy block comments.

## 10. Testing Principles
- **Pyramid Paradigm**: Maintain a robust base of unit tests, a mid-tier of component and integration tests, and a focused suite of end-to-end tests.
- **Isolation & Mocking**: Isolate tests from external networks, persistent databases, and file systems by employing mocks and stubs.
- **Continuous Execution**: Tests must run on every push and pull request, with failures blocking deployment pipelines.

## 11. Governance Rules
- **No Direct Merges**: All modifications must flow through pull requests reviewed and approved by a maintainer.
- **ADR Obligation**: Any significant architectural change, database addition, or protocol alteration must be preceded by a published Architectural Decision Record (ADR).
- **Strict Compliance**: All generated code must pass code styling rules, type safety checks, and security scans prior to merging.
