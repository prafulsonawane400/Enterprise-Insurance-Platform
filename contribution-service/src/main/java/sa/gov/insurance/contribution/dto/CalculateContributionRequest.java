package sa.gov.insurance.contribution.dto;

import jakarta.validation.constraints.DecimalMin;
import jakarta.validation.constraints.NotNull;
import java.math.BigDecimal;
import java.time.YearMonth;
import java.util.UUID;

public record CalculateContributionRequest(@NotNull UUID employeeId, @NotNull UUID employerId, @NotNull YearMonth contributionMonth, @NotNull @DecimalMin("0.00") BigDecimal salary) {
}
