# Operations runbook

## Release
1. Merge reviewed code into `main`.
2. Confirm CI tests and security scan succeed.
3. Confirm image tag/SBOM in GHCR.
4. Update the Kubernetes image reference to the immutable commit SHA tag.
5. Let Argo CD sync and Argo Rollouts perform the canary.
6. Verify health, error rate, latency, and logs before promotion.

## Rollback
- Inspect: `kubectl argo rollouts get rollout cloudops-api -n cloudops`
- Undo: `kubectl argo rollouts undo cloudops-api -n cloudops`
- Check pods/events: `kubectl get pods -n cloudops` and `kubectl describe rollout cloudops-api -n cloudops`

## Incident response
1. Declare incident and identify affected release.
2. Pause rollout if canary metrics degrade.
3. Roll back to last known good revision.
4. Inspect logs and metrics; preserve relevant evidence.
5. Restore persistent data from verified backup if required.
6. Document root cause and preventive actions.

## Disaster recovery
The demo API is stateless only in code structure, but its task list is in-memory and not durable. For production, move tasks to PostgreSQL/Amazon RDS, enable automated backups and point-in-time recovery, test restore procedures, and define RPO/RTO with stakeholders.
