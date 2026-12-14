# Architecture and request flow

```mermaid
flowchart TB
  Git[Git repository] --> CI[CI validation and image build]
  CI --> Registry[Container registry]
  Admin[Platform engineer using oc] --> API[OpenShift API]
  API --> DEV[bank-dev project]
  API --> TEST[bank-test project]
  API --> PROD[bank-prod project]
  subgraph DEV
    RBAC[Role and RoleBinding]
    Q[ResourceQuota and LimitRange]
    D[Deployment] --> P[Pods]
    P --> S[ClusterIP Service] --> R[OpenShift Route]
    NP[NetworkPolicy] -. governs ingress .-> P
  end
  Registry --> D
  R --> Client[HTTPS client]
```

## Request path
Client HTTPS -> OpenShift router (edge TLS termination) -> Service -> ready Pod. The Service selects Pods using labels; readiness controls endpoint eligibility.

## Design boundaries
A Project is a managed namespace boundary, not a separate cluster. A Service provides in-cluster discovery; a Route exposes a Service through OpenShift ingress. Edge termination encrypts client-to-router traffic; this example does not encrypt router-to-pod traffic.
