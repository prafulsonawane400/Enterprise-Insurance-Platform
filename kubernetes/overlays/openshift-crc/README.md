# OpenShift CRC overlay

Use this overlay for CRC or OpenShift local-style environments where:

- Keycloak tokens are minted from the external route
- gateway and services should talk to each other with Kubernetes service DNS
- ConfigMap changes should trigger rollout-safe pod template updates through Kustomize name hashing

## Apply

```bash
oc apply -k kubernetes/overlays/openshift-crc
```

## Behavior

- `KEYCLOAK_ISSUER_URI` uses the Keycloak route:
  `http://keycloak-insurance.apps-crc.testing/realms/insurance`
- downstream service URLs use in-cluster DNS:
  `http://employee-service:8081`, `http://employer-service:8082`, etc.
- the generated `insurance-common-config` gets a hash suffix, and Kustomize rewrites
  `configMapRef` usages in Deployments so config changes change the pod template

## Local laptop

Do not use this overlay for plain laptop Spring Boot runs.
Local runs should continue using the application defaults from each service's `application.yml`,
which point to `localhost` unless overridden by environment variables.
