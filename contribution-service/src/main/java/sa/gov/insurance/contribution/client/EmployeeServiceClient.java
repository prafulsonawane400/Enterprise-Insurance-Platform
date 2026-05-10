package sa.gov.insurance.contribution.client;

import java.util.UUID;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Component;
import sa.gov.insurance.contribution.client.dto.EmployeeSummary;

@Component
@RequiredArgsConstructor
public class EmployeeServiceClient {
    private final InsuranceServiceWebClient webClient;

    public EmployeeSummary findEmployee(UUID employeeId) {
        return webClient.get(
                "employee-service",
                "/api/v1/employees/{id}",
                employeeId,
                EmployeeSummary.class,
                employeeId);
    }
}
