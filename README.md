# Learning Intelligence Platform

The **Learning Intelligence Platform** is an enterprise-grade, AI-driven learning and knowledge orchestration ecosystem. Designed to deliver deeply personalized, adaptive learning pathways and advanced content analysis capabilities, it sets the technical standard for high-performance, modular, and AI-enabled education platforms.

---

## 1. Project Vision
To orchestrate and scale human and artificial intelligence through adaptive knowledge graphs, establishing a seamless, deterministic, and highly personalized learning environment for global enterprise operations.

## 2. Mission
To engineer a secure, highly scalable, and modular monorepo system that integrates state-of-the-art AI-driven content analyzers, intelligent learning pathways, and decentralized validation services, facilitating rapid, high-integrity engineering delivery.

## 3. Goals
- **Adaptive Precision**: Realize deep content recommendation precision by optimizing personalized path-finding algorithms.
- **Architectural Determinism**: Enforce 100% compliance with Clean Architecture and Domain-Driven Design (DDD) paradigms.
- **Zero-Downtime Scalability**: Build stateless microservices capable of scaling horizontally under intensive user traffic.
- **Autonomous Velocity**: Leverage specialized AI agent copilots for design, documentation, and exhaustive test coverage.

---

## 4. Architecture Overview
The platform employs a strictly decoupled, layered Clean Architecture structure within a monorepo format. This setup guarantees that business rules (Domain and Use Cases) remain entirely isolated from infrastructure details (frameworks, database servers, and routers).

```text
       ┌────────────────────────────────────────────────────────┐
       │                     INFRASTRUCTURE                     │
       │     (FastAPI, Express, PostgreSQL, S3, Event Brokers)  │
       └──────────────────────────┬─────────────────────────────┘
                                  │ (Implements / Consumes)
       ┌──────────────────────────▼─────────────────────────────┐
       │                ADAPTERS / REPOSITORIES                 │
       │       (Controllers, Serializers, Gateway DB Repos)     │
       └──────────────────────────┬─────────────────────────────┘
                                  │ (Invokes)
       ┌──────────────────────────▼─────────────────────────────┐
       │               USE CASES / APPLICATION                  │
       │             (Interactors, Task Orchestrators)          │
       └──────────────────────────┬─────────────────────────────┘
                                  │ (Manipulates)
       ┌──────────────────────────▼─────────────────────────────┐
       │                        DOMAIN                          │
       │       (Entities, Value Objects, Domain Events)         │
       └────────────────────────────────────────────────────────┘
```

---

## 5. Technology Stack
- **Backend Core**: Python (FastAPI) and Node.js (Express), structured under Clean Architecture rules.
- **Frontend Core**: React (TypeScript) styled strictly using Vanilla CSS (avoiding TailwindCSS unless directed).
- **Caching & Event Brokers**: Redis cache cluster and Apache Kafka or RabbitMQ messaging queues.
- **Data Tier**: PostgreSQL with SQLAlchemy or Prisma ORMs, utilizing strict migrations and zero cross-context database queries.
- **AI Tooling**: Structured agent systems configured through `.ai/GEMINI.md` guidelines.

---

## 6. Repository Structure
The monorepo organizes physical separation of codebases, architectures, and automated validations:

```text
learning-intelligence-platform/
├── .ai/                    # AI engineering standards, rules & operations guide
│   └── GEMINI.md           # Foundational mandates for AI implementation agents
├── .github/                # GitHub-specific templates and deployment workflows
│   ├── ISSUE_TEMPLATE/     # Standard issue creation guidelines
│   └── workflows/          # Automated CI/CD integration configurations
├── docs/                   # Central repository documentation and templates
│   ├── adr/                # Architectural Decision Records (ADRs)
│   ├── architecture/       # Platform-wide architecture constitutions & standards
│   ├── diagrams/           # Unified system topography & data-flow diagrams
│   ├── engineering/        # Global engineering guidelines & coding standards
│   ├── interface-control/  # Interface Control Documents (ICDs)
│   ├── module-contracts/   # Structured backend/frontend contracts
│   └── module-designs/     # Service-specific micro-designs
├── backend/                # Server-side microservices codespace
│   ├── app/                # Clean Architecture core backend structure
│   └── tests/              # Multi-tiered backend test suites
├── frontend/               # Interactive user interface codespace
├── tools/                  # Workspace utility tools and linters
├── scripts/                # Development, setup, and deployment helper scripts
├── assets/                 # Brand assets, static designs, and layouts
└── tests/                  # Unified E2E system testing suites
```

---

## 7. Development Workflow
We adhere to a robust git-branching strategy to maintain high code quality and prevent regressions:

1. **Task Alignment**: Ensure you read the associated module designs and contracts inside `docs/` before writing any code.
2. **Branch Creation**: Create atomic branches off `develop` using strict formats:
   - `feature/[issue-id]-short-description`
   - `bugfix/[issue-id]-short-description`
3. **Write Tests First**: Adopt Red-Green-Refactor methodologies to outline boundary conditions.
4. **Commit Often**: Follow the **Conventional Commits** specification.
5. **Rebase regularly**: Ensure your local branch is synchronized with `develop`.

---

## 8. Engineering Workflow
All code changes must satisfy the following Quality Gates:

```text
┌──────────────┐    ┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│  Write Code  ├───>│ Lint & Type  ├───>│ Exec Tests   ├───>│ Code Review  │
│  & Unit Tests│    │ Verification │    │ (CI Pipeline)│    │  & Approval  │
└──────────────┘    └──────────────┘    └──────────────┘    └──────────────┘
```

1. **Linting Check**: Code must compile with zero errors using standard workspace linters (`black`, `ruff`, `eslint`).
2. **Type Safety**: Bypassing type safety (e.g., using `Any` or `any`) is strictly blocked in pull requests.
3. **Test Validation**: Pull requests will execute unit, integration, and E2E checks in the CI runner. Tests must achieve 100% path coverage on changed files.
4. **Code Review**: At least one senior Implementation Engineer must manually approve all modifications.

---

## 9. Platform Roadmap
- **Phase 1: Foundation (Current)**: Establish monorepo structure, governance constitution, module contracts, ICD specifications, and empty backend folders.
- **Phase 2: Authentication & Core Identity**: Implement secure OAuth2, session, and role management boundaries.
- **Phase 3: Adaptive Engine**: Introduce dynamic pathway recommender algorithms and graph mapping databases.
- **Phase 4: Cognitive Analyzers**: Integrate AI-driven NLP engines for real-time document analysis.
- **Phase 5: Global Deployment**: Orchestrate multi-region cloud configurations with Kubernetes clusters.

---

## 10. Module Roadmap
- **`MC-010` Identity & Authorization**: High-performance authentication service.
- **`MC-020` Course Orchestrator**: Manages course domains, modules, and schedules.
- **`MC-030` Knowledge Graph**: Dynamically charts and updates user concept relationships.
- **`MC-040` Analytics & Progress Tracker**: Consumes telemetry and calculates real-time adaptive metrics.

---

## 11. Contribution Guide
Please read our comprehensive contributing terms in [CONTRIBUTING.md](./CONTRIBUTING.md) and behavior standards in [CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md).

For vulnerability reporting and patch protocols, refer to [SECURITY.md](./SECURITY.md).

---

## 12. License
Distributed under the permissive MIT License. See [LICENSE](./LICENSE) for additional details.
