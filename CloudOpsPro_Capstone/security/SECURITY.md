# Security controls and remaining production tasks

## Included controls
- Container runs as an unprivileged user.
- Kubernetes pod uses non-root UID, RuntimeDefault seccomp, read-only root filesystem, no privilege escalation and drops all Linux capabilities.
- Service account token automount is disabled.
- Minimal namespaced RBAC and ingress NetworkPolicy are included.
- GitHub Actions uses short-lived `GITHUB_TOKEN` permissions.
- Trivy scans OS and application dependencies for HIGH/CRITICAL findings.
- CycloneDX SBOM is generated as a workflow artifact.

## Before production
- Replace public EKS API CIDR with trusted office/VPN egress IPs.
- Use private cluster endpoint where operationally possible.
- Store secrets in AWS Secrets Manager/External Secrets; never in Git.
- Pin third-party GitHub Actions to immutable commit SHAs.
- Add image signing/verification (Cosign), admission policy (Kyverno or Gatekeeper), SAST and dependency update automation.
- Enable encryption at rest, audit logs, backups, and centralized alerting.
- Configure TLS ingress, authentication/authorization, rate limiting and persistent database storage.

The sample app stores tasks in process memory for demonstration; data is lost when pods restart. A production version must use a managed database with backup and restore testing.
