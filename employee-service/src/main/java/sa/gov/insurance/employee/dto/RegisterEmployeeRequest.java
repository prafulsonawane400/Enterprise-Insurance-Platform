package sa.gov.insurance.employee.dto;

import jakarta.validation.constraints.*;
import java.math.BigDecimal;
import java.util.UUID;

public record RegisterEmployeeRequest(
        @NotBlank @Pattern(regexp = "^[12][0-9]{9}$") String nationalId,
        @NotBlank @Size(max = 160) String fullName,
        @NotNull UUID employerId,
        @NotNull @DecimalMin("1500.00") BigDecimal monthlySalary) {
}
