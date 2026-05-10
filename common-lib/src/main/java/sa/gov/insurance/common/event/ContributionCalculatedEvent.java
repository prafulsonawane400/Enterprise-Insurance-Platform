package sa.gov.insurance.common.event;

import java.math.BigDecimal;
import java.time.Instant;
import java.time.YearMonth;
import java.util.UUID;

public record ContributionCalculatedEvent(
        UUID contributionId,
        UUID employeeId,
        UUID employerId,
        YearMonth contributionMonth,
        BigDecimal salary,
        BigDecimal employeeContribution,
        BigDecimal employerContribution,
        BigDecimal totalContribution,
        Instant occurredAt) {
}
