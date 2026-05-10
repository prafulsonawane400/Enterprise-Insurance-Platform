package sa.gov.insurance.employee.repository;

import java.util.Optional;
import java.util.UUID;
import org.springframework.data.jpa.repository.JpaRepository;
import sa.gov.insurance.employee.entity.Employee;

public interface EmployeeRepository extends JpaRepository<Employee, UUID> {
    Optional<Employee> findByNationalId(String nationalId);
}
