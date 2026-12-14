# Enterprise OpenShift Application Platform

A portfolio lab demonstrating platform engineering practices on Red Hat OpenShift: environment separation, RBAC, resource governance, container delivery, Services/Routes, NetworkPolicy, Helm, Kustomize, GitHub Actions, GitLab CI, and Ansible.

> This is a lab/reference project. Execute it in your own OpenShift lab and capture genuine evidence before listing it as completed. It is not a claim of production deployment experience.

## Architecture
See [`architecture/architecture.md`](architecture/architecture.md) and [`architecture/decisions.md`](architecture/decisions.md).

## Repository contents
- `app/`, `Containerfile`, `tests/`: demo HTTP application and container build.
- `k8s/base` and `k8s/overlays`: reusable Kubernetes/OpenShift manifests.
- `openshift/`: project governance, RBAC and NetworkPolicy examples.
- `helm/`: Helm chart with Deployment, Service and Route.
- `.github/workflows/`: validation and GHCR image publishing.
- `gitlab/`: alternative manual GitLab deployment pipeline.
- `automation/ansible/`: playbook to apply an overlay using an authenticated `oc` CLI.
- `docs/`: runbook, troubleshooting, security, interview guide and evidence checklist.

## Prerequisites
OpenShift lab access, `oc` CLI, Git. Optional: Podman/Docker, Helm 3, Ansible. Check:
```bash
oc whoami
oc whoami --show-server
oc version
oc get nodes
oc auth can-i create project
```
If project creation is not permitted, ask your lab administrator to create the projects or provide suitable permissions. Do not bypass RBAC.

## 1. Clone and publish the application image
```bash
git clone https://github.com/<YOUR_GITHUB_USERNAME>/enterprise-openshift-platform.git
cd enterprise-openshift-platform
podman build -t bank-app:dev -f Containerfile .
podman run --rm -p 8080:8080 bank-app:dev
```
Test `http://localhost:8080/healthz`. Push to GHCR:
```bash
export IMAGE=ghcr.io/<YOUR_GITHUB_USERNAME>/bank-app:latest
podman tag bank-app:dev "$IMAGE"
echo "$GHCR_TOKEN" | podman login ghcr.io -u <YOUR_GITHUB_USERNAME> --password-stdin
podman push "$IMAGE"
```
Prefer the included GitHub Actions workflow and `GITHUB_TOKEN` for automation. Never commit tokens or kubeconfigs. In each Kustomize overlay, set `images[0].newName` to `ghcr.io/<YOUR_GITHUB_USERNAME>/bank-app` (leave `images[0].name` matching the base image). Set `image.repository` in Helm values to the same image path.

## 2. Create projects
```bash
oc new-project bank-dev
oc new-project bank-test
oc new-project bank-prod
```
If they already exist, use `oc project bank-dev` instead of recreating them.

## 3. Apply governance and access controls
```bash
oc apply -f openshift/resource-governance/resourcequota-dev.yaml
oc apply -f openshift/resource-governance/limitrange.yaml
oc apply -f openshift/rbac/app-deployer-role.yaml
oc apply -f openshift/rbac/dev-rolebinding.yaml
```
Edit the RoleBinding first: `bank-dev-developers` is a placeholder group and must match an actual identity-provider group in your lab. Apply the sample NetworkPolicy only after reading `docs/security-design.md` and confirming the router namespace/labels:
```bash
oc apply -f openshift/network/allow-app-ingress.yaml
```

## 4. Deploy and verify
Update the image reference in `k8s/overlays/{dev,test,prod}/kustomization.yaml`, then:
```bash
oc apply -k k8s/overlays/dev
oc -n bank-dev rollout status deployment/dev-bank-app
oc -n bank-dev get deploy,pods,svc,route
HOST=$(oc -n bank-dev get route dev-bank-app -o jsonpath='{.spec.host}')
curl -k "https://${HOST}/healthz"
curl -k "https://${HOST}/api/info"
```
`-k` is only for a lab with an untrusted/default router certificate. Use normal TLS validation with a trusted certificate.

## 5. Helm
```bash
helm lint helm/bank-app
helm template bank-app helm/bank-app -n bank-dev \
  --set image.repository=ghcr.io/<YOUR_GITHUB_USERNAME>/bank-app --set image.tag=latest
helm upgrade --install bank-app helm/bank-app -n bank-dev \
  --set image.repository=ghcr.io/<YOUR_GITHUB_USERNAME>/bank-app --set image.tag=latest
```
This chart includes an OpenShift Route and therefore targets OpenShift, not vanilla Kubernetes without the Route API.

## 6. Ansible
```bash
ansible-playbook -i automation/ansible/inventory.ini \
  automation/ansible/apply-platform.yml -e overlay=dev
```
Ansible uses the existing authenticated `oc` context; it does not provision a cluster or store credentials.

## 7. CI/CD
GitHub Actions: enable Actions in repository settings. `ci.yml` runs tests; `build-push.yml` builds and publishes the image to GHCR on main/tag pushes. Update the image reference in the overlays after publishing.

GitLab alternative: `gitlab/.gitlab-ci.yml` provides validation and a manual deployment example. Configure protected CI/CD variables and a file-type `KUBECONFIG` variable; never store credentials in Git.

## 8. Troubleshooting and evidence
Use [`docs/troubleshooting.md`](docs/troubleshooting.md), [`docs/deployment-runbook.md`](docs/deployment-runbook.md), and [`docs/evidence-checklist.md`](docs/evidence-checklist.md). Add only genuine sanitized screenshots from your lab.

## Cleanup
```bash
oc delete -k k8s/overlays/dev --ignore-not-found
```
Delete projects only if you created them and are sure they contain no other lab work:
```bash
oc delete project bank-dev bank-test bank-prod
```

## Important limitations
- The app is a demo, not a banking workload.
- The sample ingress policy depends on your cluster's router namespace/labels; verify before applying.
- Edge TLS secures client-to-router traffic only; this sample does not encrypt router-to-pod traffic.
- No real secrets manager, image scanning/signing, backup/DR, production monitoring, WAF, or compliance controls are implemented.
- The prod overlay is illustrative; review sizing, PDB, autoscaling, SLOs and change controls before any real production use.
- Prefer immutable image tags/digests over `latest` in controlled environments.

## GitHub repository description
Enterprise-style Red Hat OpenShift platform lab: multi-environment projects, RBAC, quotas, NetworkPolicy, app delivery, Routes, Helm, Kustomize, GitHub Actions, GitLab CI and Ansible.

Suggested topics: `openshift`, `kubernetes`, `platform-engineering`, `devops`, `helm`, `kustomize`, `ansible`, `gitlab-ci`, `github-actions`, `rbac`, `networkpolicy`.
