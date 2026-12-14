# Architecture decisions

1. **Separate projects:** dev/test/prod have independent RBAC, quotas, and policy. Trade-off: promotion and shared dependencies need deliberate configuration.
2. **Deployment + Service + Route:** separates workload lifecycle, stable internal discovery, and OpenShift external ingress.
3. **Helm and Kustomize examples:** Helm demonstrates templated releases; Kustomize demonstrates base/overlay composition. In a real service, standardize ownership and avoid managing the same objects through both tools simultaneously.
4. **Namespace-scoped RBAC:** routine application deployment does not require cluster-admin.
