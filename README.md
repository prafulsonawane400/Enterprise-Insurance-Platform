# Enterprise Insurance Platform

Java 21 and Spring Boot 3 microservices platform for employee, employer, contribution, batch, notification, identity, and integration workflows.


## 🏗️ Architecture Overview

![Insurance Platform Architecture](docs/images/insurance-platform.png)

## Modules

- `api-gateway`: entry point and routing
- `employee-service`: employee registration and lookup
- `employer-service`: employer registration and lookup
- `contribution-service`: contribution calculation and history
- `batch-service`: monthly contribution batch job
- `notification-service`: Kafka consumer for contribution events
- `identity-service`: identity provisioning boundary
- `integration-service`: external REST to Kafka bridge
- `common-lib`: shared API, security, exception, and event classes
- `config-server`: Spring Cloud Config server

## Local Setup

```bash
cd docker
docker compose up -d
cd ..
mvn clean verify
mvn -pl employee-service -am spring-boot:run
```

Keycloak imports realm `insurance` with client `insurance-platform` and roles `ROLE_ADMIN`, `ROLE_EMPLOYER`, `ROLE_EMPLOYEE`.

## Main Services

- API Gateway: `http://localhost:8088`
- Employee Service: `http://localhost:8081`
- Employer Service: `http://localhost:8082`
- Contribution Service: `http://localhost:8083`
- Batch Service: `http://localhost:8084`
- Notification Service: `http://localhost:8085`
- Identity Service: `http://localhost:8086`
- Integration Service: `http://localhost:8087`
- Config Server: `http://localhost:8888`

## Simple Flow

1. Create an employer.
2. Create an employee linked to that employer.
3. Calculate a contribution for that employee.
4. Contribution data is stored and an event is published to Kafka.

## API Examples

### Register Employer

```http
POST /api/v1/employers
Authorization: Bearer <admin-token>
Content-Type: application/json

{
  "registrationNumber": "7001234567",
  "legalName": "Riyadh Advanced Manufacturing Co",
  "sector": "Manufacturing"
}
```

### Register Employee

```http
POST /api/v1/employees
Authorization: Bearer <admin-or-employer-token>
Content-Type: application/json

{
  "nationalId": "1999999999",
  "fullName": "Ahmed Ali Al-Saud",
  "employerId": "22222222-2222-2222-2222-222222222222",
  "monthlySalary": 12000.00
}
```

### Calculate Contribution

```http
POST /api/v1/contributions/calculate
Authorization: Bearer <admin-or-employer-token>
Content-Type: application/json

{
  "employeeId": "11111111-1111-1111-1111-111111111111",
  "employerId": "22222222-2222-2222-2222-222222222222",
  "contributionMonth": "2026-04",
  "salary": 12000.00
}
```

## Observability

- Prometheus: `http://localhost:9090`
- Grafana: `http://localhost:3000`
- Jaeger: `http://localhost:16686`
- Service metrics: `/actuator/prometheus`
- Swagger UI: `/swagger-ui.html`

## Kubernetes / OpenShift

```bash
oc apply -f kubernetes/base
oc apply -f kubernetes/services
```

Deployment manifests include Linkerd injection annotations, readiness/liveness probes, ConfigMap, Secret, Services, and OpenShift Routes.

For CRC / OpenShift local testing, prefer the Kustomize overlay:

```bash
oc apply -k kubernetes/overlays/openshift-crc
```

This overlay uses the Keycloak Route issuer and generates the shared ConfigMap so configuration
changes propagate through Deployment pod templates.
