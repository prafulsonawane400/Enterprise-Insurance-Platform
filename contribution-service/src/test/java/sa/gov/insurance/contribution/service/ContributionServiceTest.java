package sa.gov.insurance.contribution.service;

import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.*;
import java.math.BigDecimal;
import java.time.YearMonth;
import java.util.Optional;
import java.util.UUID;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import org.springframework.kafka.core.KafkaTemplate;
import sa.gov.insurance.common.event.ContributionCalculatedEvent;
import sa.gov.insurance.contribution.dto.CalculateContributionRequest;
import sa.gov.insurance.contribution.entity.Contribution;
import sa.gov.insurance.contribution.repository.ContributionRepository;

@ExtendWith(MockitoExtension.class)
class ContributionServiceTest {
    @Mock ContributionRepository repository;
    @Mock ContributionMapper mapper;
    @Mock KafkaTemplate<String, ContributionCalculatedEvent> kafkaTemplate;
    @InjectMocks ContributionService service;

    @Test
    void calculateAppliesTenPercentForEmployeeAndEmployer() {
        var request = new CalculateContributionRequest(UUID.randomUUID(), UUID.randomUUID(), YearMonth.of(2026, 4), new BigDecimal("10000.00"));
        when(repository.findByEmployeeIdAndContributionMonth(request.employeeId(), "2026-04")).thenReturn(Optional.empty());
        when(repository.save(any(Contribution.class))).thenAnswer(invocation -> invocation.getArgument(0));
        service.calculate(request);
        verify(repository).save(argThat(c -> c.getEmployeeContribution().compareTo(new BigDecimal("1000.00")) == 0 && c.getTotalContribution().compareTo(new BigDecimal("2000.00")) == 0));
    }
}
