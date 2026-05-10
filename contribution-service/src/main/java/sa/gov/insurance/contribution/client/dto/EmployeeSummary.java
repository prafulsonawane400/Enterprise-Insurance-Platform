package sa.gov.insurance.contribution.client.dto;

import java.math.BigDecimal;
import java.time.Instant;
import java.util.UUID;

public record EmployeeSummary(
        UUID id,
        String nationalId,
        String fullName,
        UUID employerId,
        BigDecimal monthlySalary,
        String status,
        Instant createdAt) {
}
