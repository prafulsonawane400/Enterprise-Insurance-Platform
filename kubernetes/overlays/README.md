# Kubernetes overlays

The base manifests under `kubernetes/base` and `kubernetes/services` are sized for CRC/OpenShift Local:

- one replica per service
- no Linkerd sidecar injection by default
- bounded CPU and memory requests/limits

Use overlays when you explicitly want Linkerd injection.

## OpenShift CRC

Use the CRC overlay for OpenShift local-style testing:

```bash
oc apply -k kubernetes/overlays/openshift-crc
```

This overlay:

- uses the Keycloak Route issuer instead of the internal Keycloak service issuer
- sets gateway downstream URLs to Kubernetes service DNS
- generates the shared ConfigMap so config changes change pod specs and trigger rollouts

## CRC-friendly Linkerd core

Inject only the request path you usually demonstrate locally:

```bash
oc apply -k kubernetes/overlays/linkerd-core
```

This injects:

- api-gateway
- employee-service
- employer-service
- contribution-service

## Full Linkerd

Use this only on a cluster with enough capacity:

```bash
oc apply -k kubernetes/overlays/linkerd-all
```

On CRC, full Linkerd plus Linkerd Viz plus all services is likely to overload the single-node VM.
