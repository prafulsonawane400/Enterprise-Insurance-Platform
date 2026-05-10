package sa.gov.insurance.contribution.client;

import java.util.UUID;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Component;
import sa.gov.insurance.contribution.client.dto.EmployerSummary;

@Component
@RequiredArgsConstructor
public class EmployerServiceClient {
    private final InsuranceServiceWebClient webClient;

    public EmployerSummary findEmployer(UUID employerId) {
        return webClient.get(
                "employer-service",
                "/api/v1/employers/{id}",
                employerId,
                EmployerSummary.class,
                employerId);
    }
}
