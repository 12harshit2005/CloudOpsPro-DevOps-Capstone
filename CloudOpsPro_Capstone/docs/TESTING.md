# Test and acceptance plan

| Test | Command/evidence | Expected result |
|---|---|---|
| Unit/API tests | `pytest -q` | All tests pass |
| Lint | `ruff check app tests` | No lint errors |
| Container build | `docker build -f docker/Dockerfile -t cloudopspro:local .` | Image builds |
| Local health | `curl http://localhost:5000/health` | HTTP 200 |
| Task create | POST `/tasks` JSON title | HTTP 201 |
| Invalid input | POST empty title | HTTP 400 |
| Metrics | GET `/metrics` | Prometheus metrics returned |
| Kubernetes rollout | `kubectl argo rollouts get rollout cloudops-api -n cloudops` | Canary progresses to healthy |
| Recovery | `kubectl argo rollouts undo cloudops-api -n cloudops` | Previous revision restored |

Record actual test date, tool versions, outputs and screenshots in the final report. Do not state tests passed until executed in your environment.
