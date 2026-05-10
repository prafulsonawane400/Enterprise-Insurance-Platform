package sa.gov.insurance.identity.dto;

import jakarta.validation.constraints.Email;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotEmpty;
import java.util.Set;

public record UserProvisionRequest(@NotBlank String username, @Email String email, @NotEmpty Set<String> roles) {
}
