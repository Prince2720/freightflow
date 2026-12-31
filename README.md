# FreightFlow AI

Starter repository. Only health checks and a mock delay prediction work today.

## Who does what
**A** = Prince2720 (ML and agents). **B** = @saketanalyst-eng (platform). **Both** = agree together.

| Path | What goes here | Owner |
|---|---|---|
| `services/ml` | Delay, ETA, price models; prediction API | A |
| `services/agent` | LangGraph workflows, approvals, LLM gateway | A |
| `services/core` | Identity, customers, carriers, shipments, billing | B |
| `services/tracking` | Shipment events and timeline | B |
| `services/worker` | Notifications, file processing jobs | B (A adds OCR and extraction) |
| `frontend` | Next.js portals | B |
| `libs/platform` | Auth, logging, outbox only | B |
| `infra` | Docker Compose, deployment | B (A reviews) |
| `contracts` | API and event formats | Both |
| `.github` | CI, code owners, PR template | Both |
| `docs` | Git guide and decisions | Both |

## Flow
    frontend (B) -> core (B) -> ml (A): "what is the delay risk?"
    core / tracking (B) -> events -> agent (A) -> proposes action -> a person approves -> core (B) executes

The frontend, events and agent are planned and not built yet.

## Run
    cp .env.example .env
    docker compose -f infra/compose/docker-compose.yml --env-file .env up --build

Core: http://localhost:8000/health  ML: http://localhost:8001/docs

## Build order
| Stage | A | B |
|---|---|---|
| 1 | Audit dataset | Database and login |
| 2 | Baseline model | Shipment APIs |
| 3 | Replace mock prediction | Portal; core calls ML |
| 4 | Events and risk alerts | Tracking and publishing events |
| 5 | Agent with approval | Approval screen |
| 6 | Testing and deployment together | |

Start with `docs/GIT_GUIDE.md`.
