package sa.gov.insurance.employee.service;

import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.*;
import java.math.BigDecimal;
import java.util.Optional;
import java.util.UUID;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import sa.gov.insurance.employee.dto.RegisterEmployeeRequest;
import sa.gov.insurance.employee.entity.Employee;
import sa.gov.insurance.employee.entity.EmployeeStatus;
import sa.gov.insurance.employee.repository.EmployeeRepository;

@ExtendWith(MockitoExtension.class)
class EmployeeServiceTest {
    @Mock EmployeeRepository repository;
    @Mock EmployeeMapper mapper;
    @InjectMocks EmployeeService service;

    @Test
    void registerPersistsMappedEmployee() {
        var request = new RegisterEmployeeRequest("1999999999", "Ahmed Ali", UUID.randomUUID(), new BigDecimal("10000.00"));
        var employee = Employee.builder().nationalId(request.nationalId()).fullName(request.fullName()).employerId(request.employerId()).monthlySalary(request.monthlySalary()).status(EmployeeStatus.ACTIVE).build();
        when(repository.findByNationalId(request.nationalId())).thenReturn(Optional.empty());
        when(mapper.toEntity(request)).thenReturn(employee);
        when(repository.save(any(Employee.class))).thenReturn(employee);
        service.register(request);
        verify(repository).save(employee);
    }
}
