package sa.gov.insurance.contribution.exception;

import java.util.UUID;
import sa.gov.insurance.common.exception.BusinessException;

public class EmployeeNotFoundException extends BusinessException {
    public EmployeeNotFoundException(UUID employeeId) {
        super("EMPLOYEE_NOT_FOUND", "Employee %s was not found".formatted(employeeId));
    }
}
