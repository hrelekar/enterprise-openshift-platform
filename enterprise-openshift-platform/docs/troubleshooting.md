# Troubleshooting

| Symptom | Checks | Likely areas |
|---|---|---|
| Pending | `oc describe pod`; events; quota | Capacity, quota, PVC, scheduling constraints |
| ImagePullBackOff | `oc describe pod` | Image/tag, registry auth, network |
| CrashLoopBackOff | `oc logs POD`; `--previous` | Startup error, config, process exit |
| Probe failure | `oc describe pod`; inspect path/port | App not ready, incorrect probe, slow startup |
| Route 503 | `oc get route,svc,endpoints`; pod readiness | Selector/port mismatch, no ready endpoints, NetworkPolicy |
| Forbidden | `oc auth can-i VERB RESOURCE -n PROJECT` | Missing Role/RoleBinding or wrong identity |
| Quota exceeded | `oc describe resourcequota` | Aggregate requests/limits or object count |

Useful bundle:
```bash
oc get pods -n bank-dev -o wide
oc get events -n bank-dev --sort-by=.lastTimestamp
oc describe deployment dev-bank-app -n bank-dev
oc logs deployment/dev-bank-app -n bank-dev
oc get svc,endpoints,route -n bank-dev
oc get networkpolicy -n bank-dev
```
Never publish tokens, kubeconfigs, secrets, customer data, or sensitive hostnames.
