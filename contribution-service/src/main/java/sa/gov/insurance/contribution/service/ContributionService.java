package sa.gov.insurance.contribution.service;

import java.math.BigDecimal;
import java.math.RoundingMode;
import java.time.Instant;
import java.util.List;
import java.util.Objects;
import java.util.UUID;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import sa.gov.insurance.common.event.ContributionCalculatedEvent;
import sa.gov.insurance.common.exception.BusinessException;
import sa.gov.insurance.contribution.client.EmployeeServiceClient;
import sa.gov.insurance.contribution.client.EmployerServiceClient;
import sa.gov.insurance.contribution.dto.CalculateContributionRequest;
import sa.gov.insurance.contribution.dto.ContributionResponse;
import sa.gov.insurance.contribution.entity.Contribution;
import sa.gov.insurance.contribution.exception.EmployeeEmployerMismatchException;
import sa.gov.insurance.contribution.repository.ContributionRepository;

@Slf4j @Service @RequiredArgsConstructor
public class ContributionService {
    public static final String TOPIC = "contribution.calculated";
    private static final BigDecimal RATE = new BigDecimal("0.10");
    private final ContributionRepository repository;
    private final ContributionMapper mapper;
    private final KafkaTemplate<String, ContributionCalculatedEvent> kafkaTemplate;
    private final EmployeeServiceClient employeeServiceClient;
    private final EmployerServiceClient employerServiceClient;

    @Transactional
    public ContributionResponse calculate(CalculateContributionRequest request) {
        var month = request.contributionMonth().toString();
        repository.findByEmployeeIdAndContributionMonth(request.employeeId(), month).ifPresent(existing -> {
            throw new BusinessException("CONTRIBUTION_EXISTS", "Contribution already calculated for employee and month");
        });
        var employee = employeeServiceClient.findEmployee(request.employeeId());
        employerServiceClient.findEmployer(request.employerId());
        if (!Objects.equals(employee.employerId(), request.employerId())) {
            throw new EmployeeEmployerMismatchException(request.employeeId(), request.employerId());
        }
        var employeeAmount = request.salary().multiply(RATE).setScale(2, RoundingMode.HALF_UP);
        var employerAmount = request.salary().multiply(RATE).setScale(2, RoundingMode.HALF_UP);
        var contribution = Contribution.builder()
                .employeeId(request.employeeId())
                .employerId(request.employerId())
                .contributionMonth(month)
                .salary(request.salary())
                .employeeContribution(employeeAmount)
                .employerContribution(employerAmount)
                .totalContribution(employeeAmount.add(employerAmount))
                .calculatedAt(Instant.now())
                .build();
        var saved = repository.save(contribution);
        kafkaTemplate.send(TOPIC, saved.getEmployeeId().toString(), toEvent(saved));
        log.info("contribution_calculated id={} employeeId={} month={}", saved.getId(), saved.getEmployeeId(), month);
        return mapper.toResponse(saved);
    }

    @Transactional(readOnly = true)
    public List<ContributionResponse> history(UUID employeeId) {
        return repository.findByEmployeeIdOrderByContributionMonthDesc(employeeId).stream().map(mapper::toResponse).toList();
    }

    private ContributionCalculatedEvent toEvent(Contribution saved) {
        return new ContributionCalculatedEvent(saved.getId(), saved.getEmployeeId(), saved.getEmployerId(), saved.month(), saved.getSalary(), saved.getEmployeeContribution(), saved.getEmployerContribution(), saved.getTotalContribution(), saved.getCalculatedAt());
    }
}
