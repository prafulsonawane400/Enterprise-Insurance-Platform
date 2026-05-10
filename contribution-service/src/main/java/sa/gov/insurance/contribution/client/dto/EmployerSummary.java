package sa.gov.insurance.contribution.client.dto;

import java.time.Instant;
import java.util.UUID;

public record EmployerSummary(
        UUID id,
        String registrationNumber,
        String legalName,
        String sector,
        String status,
        Instant createdAt) {
}
