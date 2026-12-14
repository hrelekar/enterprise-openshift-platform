# Deployment runbook

## Pre-checks
```bash
oc whoami
oc project bank-dev
oc get nodes
oc get resourcequota,limitrange
```

## Deploy
```bash
oc apply -k k8s/overlays/dev
oc rollout status deployment/dev-bank-app -n bank-dev --timeout=120s
```

## Verify
```bash
oc get deploy,pods,svc,route -n bank-dev
oc get endpoints dev-bank-app -n bank-dev
HOST=$(oc get route dev-bank-app -n bank-dev -o jsonpath='{.spec.host}')
curl -k "https://${HOST}/healthz"
curl -k "https://${HOST}/api/info"
```
`-k` is only for a lab using an untrusted/default router certificate. Use normal certificate validation when the route certificate is trusted.

## Rollback
```bash
oc rollout history deployment/dev-bank-app -n bank-dev
oc rollout undo deployment/dev-bank-app -n bank-dev
```
For Helm-managed releases use `helm history` and `helm rollback`. Do not mix Helm ownership and direct `oc apply` ownership for the same release.
