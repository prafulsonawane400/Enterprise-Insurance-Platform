package sa.gov.insurance.contribution.exception;

import java.util.UUID;
import sa.gov.insurance.common.exception.BusinessException;

public class EmployeeEmployerMismatchException extends BusinessException {
    public EmployeeEmployerMismatchException(UUID employeeId, UUID employerId) {
        super(
                "EMPLOYEE_EMPLOYER_MISMATCH",
                "Employee %s is not associated with employer %s".formatted(employeeId, employerId));
    }
}
