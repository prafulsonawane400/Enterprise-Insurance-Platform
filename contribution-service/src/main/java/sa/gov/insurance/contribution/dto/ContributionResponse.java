package sa.gov.insurance.contribution.dto;

import java.math.BigDecimal;
import java.time.Instant;
import java.time.YearMonth;
import java.util.UUID;

public record ContributionResponse(UUID id, UUID employeeId, UUID employerId, YearMonth contributionMonth, BigDecimal salary, BigDecimal employeeContribution, BigDecimal employerContribution, BigDecimal totalContribution, Instant calculatedAt) {
}
