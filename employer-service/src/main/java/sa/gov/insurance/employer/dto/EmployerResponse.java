package sa.gov.insurance.employer.dto;

import java.time.Instant;
import java.util.UUID;
import sa.gov.insurance.employer.entity.EmployerStatus;

public record EmployerResponse(UUID id, String registrationNumber, String legalName, String sector, EmployerStatus status, Instant createdAt) {
}
