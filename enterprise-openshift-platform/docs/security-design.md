# Security design

Implemented: namespace-scoped Role/RoleBinding, non-root container intent, no privilege escalation, drop all capabilities, RuntimeDefault seccomp, resource requests/limits, probes, edge TLS Route, ingress NetworkPolicy.

Before relying on this in a real environment:
- Replace `bank-dev-developers` with an actual identity-provider group.
- Verify the router namespace and labels used by your cluster. A selector mismatch can block Route traffic.
- Add required egress rules if you later implement default-deny egress.
- Use trusted certificates; avoid `curl -k` outside lab diagnosis.
- Pin image tags/digests, scan/sign images, and protect registry credentials.
- Test the image under the cluster's restricted SCC and confirm assigned UID behavior.
- Add approved secret management, audit, backup/restore, observability, DR, and change controls.
