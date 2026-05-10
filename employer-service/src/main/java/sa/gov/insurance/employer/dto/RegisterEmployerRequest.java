package sa.gov.insurance.employer.dto;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Size;

public record RegisterEmployerRequest(@NotBlank @Size(max = 30) String registrationNumber, @NotBlank @Size(max = 180) String legalName, @NotBlank @Size(max = 120) String sector) {
}
