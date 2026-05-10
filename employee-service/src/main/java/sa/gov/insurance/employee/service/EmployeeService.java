package sa.gov.insurance.employee.service;

import java.util.List;
import java.util.UUID;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import sa.gov.insurance.common.exception.BusinessException;
import sa.gov.insurance.employee.dto.EmployeeResponse;
import sa.gov.insurance.employee.dto.RegisterEmployeeRequest;
import sa.gov.insurance.employee.repository.EmployeeRepository;

@Slf4j @Service @RequiredArgsConstructor
public class EmployeeService {
    private final EmployeeRepository repository;
    private final EmployeeMapper mapper;

    @Transactional
    public EmployeeResponse register(RegisterEmployeeRequest request) {
        repository.findByNationalId(request.nationalId()).ifPresent(existing -> {
            throw new BusinessException("EMPLOYEE_EXISTS", "Employee already registered");
        });
        var saved = repository.save(mapper.toEntity(request));
        log.info("employee_registered id={} employerId={}", saved.getId(), saved.getEmployerId());
        return mapper.toResponse(saved);
    }

    @Transactional(readOnly = true)
    public EmployeeResponse find(UUID id) {
        return repository.findById(id).map(mapper::toResponse)
                .orElseThrow(() -> new BusinessException("EMPLOYEE_NOT_FOUND", "Employee not found"));
    }

    @Transactional(readOnly = true)
    public List<EmployeeResponse> list() {
        return repository.findAll().stream().map(mapper::toResponse).toList();
    }
}
