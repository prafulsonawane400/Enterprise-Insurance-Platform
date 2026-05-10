package sa.gov.insurance.employee.dto;

import java.math.BigDecimal;
import java.time.Instant;
import java.util.UUID;
import sa.gov.insurance.employee.entity.EmployeeStatus;

public record EmployeeResponse(UUID id, String nationalId, String fullName, UUID employerId, BigDecimal monthlySalary, EmployeeStatus status, Instant createdAt) {
}
