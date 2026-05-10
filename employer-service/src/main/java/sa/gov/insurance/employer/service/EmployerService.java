package sa.gov.insurance.employer.service;

import java.util.List;
import java.util.UUID;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import sa.gov.insurance.common.exception.BusinessException;
import sa.gov.insurance.employer.dto.EmployerResponse;
import sa.gov.insurance.employer.dto.RegisterEmployerRequest;
import sa.gov.insurance.employer.repository.EmployerRepository;

@Slf4j @Service @RequiredArgsConstructor
public class EmployerService {
    private final EmployerRepository repository;
    private final EmployerMapper mapper;

    @Transactional
    public EmployerResponse register(RegisterEmployerRequest request) {
        repository.findByRegistrationNumber(request.registrationNumber()).ifPresent(existing -> {
            throw new BusinessException("EMPLOYER_EXISTS", "Employer already registered");
        });
        var saved = repository.save(mapper.toEntity(request));
        log.info("employer_registered id={} registrationNumber={}", saved.getId(), saved.getRegistrationNumber());
        return mapper.toResponse(saved);
    }

    @Transactional(readOnly = true)
    public EmployerResponse find(UUID id) {
        return repository.findById(id).map(mapper::toResponse)
                .orElseThrow(() -> new BusinessException("EMPLOYER_NOT_FOUND", "Employer not found"));
    }

    @Transactional(readOnly = true)
    public List<EmployerResponse> list() {
        return repository.findAll().stream().map(mapper::toResponse).toList();
    }
}
