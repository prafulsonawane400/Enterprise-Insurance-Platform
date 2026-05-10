package sa.gov.insurance.batch.dto;

import java.math.BigDecimal;
import java.util.List;
import java.util.UUID;

public record EmployeeSalaryRecord(UUID employeeId, UUID employerId, BigDecimal salary) {
    public static List<EmployeeSalaryRecord> sample() {
        return List.of(new EmployeeSalaryRecord(UUID.fromString("11111111-1111-1111-1111-111111111111"), UUID.fromString("22222222-2222-2222-2222-222222222222"), new BigDecimal("12000.00")));
    }
}
