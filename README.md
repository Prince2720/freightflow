# FreightFlow AI

Starter repository. Only health checks and a mock delay prediction work today.

## Who does what
- **Prince2720**: ML and agents
- **saketanalyst-eng**: platform
- **Both**: agree together

| Path | What goes here | Owner |
|---|---|---|
| `services/ml` | Delay, ETA, price models; prediction API | Prince2720 |
| `services/agent` | LangGraph workflows, approvals, LLM gateway | Prince2720 |
| `services/core` | Identity, customers, carriers, shipments, billing | saketanalyst-eng |
| `services/tracking` | Shipment events and timeline | saketanalyst-eng |
| `services/worker` | Notifications, file processing jobs | saketanalyst-eng (Prince2720 adds OCR) |
| `frontend` | Next.js portals | saketanalyst-eng |
| `libs/platform` | Auth, logging, outbox only | saketanalyst-eng |
| `infra` | Docker Compose, deployment | saketanalyst-eng (Prince2720 reviews) |
| `contracts` | API and event formats | Both |
| `.github` | CI, code owners, PR template | Both |
| `docs` | Git guide and decisions | Both |

## Flow
    frontend (saketanalyst-eng) -> core (saketanalyst-eng) -> ml (Prince2720): "what is the delay risk?"
    core / tracking (saketanalyst-eng) -> events -> agent (Prince2720) -> proposes action -> a person approves -> core executes

The frontend, events and agent are planned and not built yet.

## Run
    cp .env.example .env
    docker compose -f infra/compose/docker-compose.yml --env-file .env up --build

Core: http://localhost:8000/health  ML: http://localhost:8001/docs

## Build order
| Stage | Prince2720 | saketanalyst-eng |
|---|---|---|
| 1 | Audit dataset | Database and login |
| 2 | Baseline model | Shipment APIs |
| 3 | Replace mock prediction | Portal; core calls ML |
| 4 | Events and risk alerts | Tracking and publishing events |
| 5 | Agent with approval | Approval screen |
| 6 | Testing and deployment together | Testing and deployment together |

Start with `docs/GIT_GUIDE.md`.
