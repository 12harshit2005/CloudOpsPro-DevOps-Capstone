# CloudOps Pro — End-to-End DevOps Automation Platform

**Capstone author:** Harshit Sharma | **Roll No.:** 2301010035  
**Programme:** B.Tech CSE (Core), Section A | **K.R. Mangalam University**

CloudOps Pro demonstrates an end-to-end software delivery workflow for a small Flask task-management API. It includes source control, automated testing, container builds, vulnerability scanning, Kubernetes deployment, Terraform-based AWS infrastructure, progressive delivery, metrics, logs, and recovery procedures.

> **Important:** This repository is a reproducible capstone implementation template. A live cloud deployment is not claimed. AWS resources incur charges. Configure credentials and review costs before applying Terraform. Replace all example domains, account IDs, image names, and secrets.

## Architecture

```mermaid
flowchart LR
  Dev[Developer] --> Git[GitHub Repository]
  Git --> CI[GitHub Actions]
  CI --> Test[Pytest + lint]
  Test --> Scan[Trivy image scan]
  Scan --> Registry[GHCR Container Registry]
  Registry --> CD[Argo CD]
  CD --> Rollout[Argo Rollouts Canary]
  Rollout --> K8s[Kubernetes / EKS]
  TF[Terraform] --> K8s
  K8s --> Prom[Prometheus]
  Prom --> Graf[Grafana]
  K8s --> Alloy[Grafana Alloy]
  Alloy --> Loki[Loki]
  Loki --> Graf
```

## Repository map

- `app/` Flask API and health endpoints
- `tests/` automated API tests
- `.github/workflows/` CI and image publishing
- `docker/` container build definition
- `k8s/` Kubernetes resources, RBAC, policies and rollout
- `argocd/` GitOps application definition
- `terraform/` AWS VPC and EKS infrastructure
- `observability/` Prometheus/Grafana/Loki configuration notes
- `security/` security checklist and SBOM guidance
- `scripts/` operational helper scripts
- `sample-data/` sample API payload and sample logs
- `docs/` architecture and capstone report source

## Run locally

Requirements: Python 3.11+, Docker, Docker Compose (optional).

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
pytest -q
python -m app.main
```

API: `http://localhost:5000`  
Health: `http://localhost:5000/health`  
Readiness: `http://localhost:5000/ready`  
Metrics: `http://localhost:5000/metrics`

Or run in Docker:

```bash
docker build -f docker/Dockerfile -t cloudopspro:local .
docker run --rm -p 5000:5000 cloudopspro:local
```

## CI/CD workflow

1. Push or open a pull request against `main`.
2. GitHub Actions installs dependencies and runs tests.
3. On a push to `main`, the workflow builds an OCI image and pushes it to GHCR.
4. Trivy scans the image and generates an SBOM artifact.
5. Argo CD reconciles Kubernetes manifests from Git.
6. Argo Rollouts performs a canary rollout with pause/analysis gates.

Set GitHub repository permissions to allow package publishing. The workflow uses the built-in `GITHUB_TOKEN`; no registry password is stored in source code.

## Deploy to Kubernetes

Build and push an image first, then set the image in `k8s/rollout.yaml` to your GHCR image. Create a namespace and apply:

```bash
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/serviceaccount-rbac.yaml
kubectl apply -f k8s/networkpolicy.yaml
kubectl apply -f k8s/service.yaml
kubectl apply -f k8s/rollout.yaml
```

Argo Rollouts controller and kubectl plugin must be installed in the cluster. For GitOps, install Argo CD and apply `argocd/application.yaml`.

## Terraform (AWS EKS)

Review `terraform/README.md`. Configure AWS credentials locally, edit variables, then:

```bash
cd terraform
terraform init
terraform fmt -check
terraform validate
terraform plan
# Apply only after reviewing cost and security implications:
terraform apply
```

Never commit `terraform.tfstate`, credentials, kubeconfigs, or `.tfvars` containing secrets.

## Observability

The application exposes Prometheus metrics at `/metrics` and structured JSON logs to stdout. Configure Prometheus to scrape the `cloudops-api` service. Deploy Grafana, Prometheus, Loki and Grafana Alloy using the official Helm charts/maintained chart versions in your environment. See `observability/README.md`.

## Security and recovery

- Non-root container, read-only root filesystem, dropped Linux capabilities.
- Kubernetes RBAC with a dedicated service account.
- NetworkPolicy restricts ingress to the API.
- Trivy image scanning and SBOM generation in CI.
- Secrets are injected through Kubernetes Secrets or an external secret manager; do not commit secret values.
- Rollback: `kubectl argo rollouts undo cloudops-api -n cloudops`; inspect history with `kubectl argo rollouts history cloudops-api -n cloudops`.
- Infrastructure recovery: keep Terraform state in a protected remote backend with locking for team use; back up state and application data.

## Evidence checklist for submission

Capture your own screenshots after running the workflow:
1. GitHub repository with commit history.
2. GitHub Actions successful test/build/scan run.
3. GHCR image and SBOM artifact.
4. `kubectl get pods,svc,rollouts -n cloudops`.
5. Argo Rollouts canary status.
6. Grafana dashboard showing request metrics.
7. Loki log query showing application logs.
8. Terraform plan/validate output (redact account identifiers).

Do not paste fabricated screenshots or report a successful cloud deployment unless you have actually completed it.
