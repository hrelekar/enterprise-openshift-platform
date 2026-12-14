# Interview guide

## 90-second explanation
I built a lab-based enterprise application platform on Red Hat OpenShift. I separated development, test, and production into projects and applied project-level governance with ResourceQuota and LimitRange. I created a least-privilege Role/RoleBinding for application deployers, packaged a small non-root HTTP application, and deployed it with Deployment, Service, and an edge-terminated Route. I added health probes and an ingress NetworkPolicy. For repeatable delivery, I provided Helm and Kustomize configurations, CI examples, and an Ansible playbook that applies an environment overlay. I validated rollout, endpoints, route response, access controls, and resource policies in my lab.

Use this explanation only after you execute and verify the steps; describe it as a lab project, not production experience.

## Interview questions
- **Why separate projects?** Independent RBAC, quotas, policies, and lifecycle by environment; projects are managed namespaces, not separate clusters.
- **Deployment vs Pod?** A Deployment manages ReplicaSets and desired replicas; a Pod is the workload execution unit.
- **Service vs Route?** Service is stable in-cluster discovery; Route exposes a Service through OpenShift ingress.
- **Quota vs LimitRange?** Quota caps aggregate project consumption; LimitRange sets per-resource defaults and bounds.
- **Readiness vs liveness?** Readiness gates traffic; liveness triggers restart when the process is unhealthy. Startup probes protect slow starts.
- **Role vs ClusterRole?** Role is namespace-scoped; ClusterRole can define cluster-wide permissions or be bound in a namespace.
- **Helm vs Kustomize?** Helm templates/package releases; Kustomize composes bases and overlays.
- **How investigate Pending?** Describe Pod, events, quota, capacity, PVC, taints/tolerations and scheduling constraints.
- **How investigate Route 503?** Check Route target/port, Service selector, endpoints, readiness, router and NetworkPolicy.

## STAR scenario: team asks for cluster-admin
Situation: a team reports deployment failures and requests cluster-admin. Task: enable delivery without increasing cluster-wide risk. Action: identify the denied API operation, grant only the required verbs/resources through a project Role and RoleBinding, then validate with `oc auth can-i` or a test identity. Result: deployment access is limited to the approved project. Adapt this to what you actually performed; do not invent a production incident.
