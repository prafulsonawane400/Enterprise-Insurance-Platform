package sa.gov.insurance.contribution.exception;

import java.util.UUID;
import sa.gov.insurance.common.exception.BusinessException;

public class EmployerNotFoundException extends BusinessException {
    public EmployerNotFoundException(UUID employerId) {
        super("EMPLOYER_NOT_FOUND", "Employer %s was not found".formatted(employerId));
    }
}
