# Observability deployment guide

The API provides:
- `/health` liveness response
- `/ready` readiness response
- `/metrics` Prometheus exposition format
- JSON logs on stdout, suitable for container log collection

Recommended lab deployment:
1. Install Prometheus and Grafana using the Prometheus Community `kube-prometheus-stack` Helm chart.
2. Configure a scrape target for service `cloudops-api.cloudops.svc.cluster.local:80` (or use a ServiceMonitor after installing the Prometheus Operator CRDs).
3. Install Loki using the Grafana Loki chart.
4. Install Grafana Alloy as a DaemonSet to collect container stdout logs and forward them to Loki.
5. Add Grafana dashboards for request rate, error ratio, and latency percentiles.

Example PromQL:
- Request rate: `sum(rate(cloudops_http_requests_total[5m]))`
- 5xx rate: `sum(rate(cloudops_http_requests_total{status=~"5.."}[5m]))`
- p95 latency: `histogram_quantile(0.95, sum(rate(cloudops_http_request_duration_seconds_bucket[5m])) by (le))`

Keep monitoring components in a dedicated `monitoring` namespace. Configure authentication, TLS, retention, persistent storage, and access controls before production use.
