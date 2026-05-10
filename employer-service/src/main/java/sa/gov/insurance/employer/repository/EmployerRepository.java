package sa.gov.insurance.employer.repository;

import java.util.Optional;
import java.util.UUID;
import org.springframework.data.jpa.repository.JpaRepository;
import sa.gov.insurance.employer.entity.Employer;

public interface EmployerRepository extends JpaRepository<Employer, UUID> {
    Optional<Employer> findByRegistrationNumber(String registrationNumber);
}
