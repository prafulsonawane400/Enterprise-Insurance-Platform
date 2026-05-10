package sa.gov.insurance.contribution.repository;

import java.util.List;
import java.util.Optional;
import java.util.UUID;
import org.springframework.data.jpa.repository.JpaRepository;
import sa.gov.insurance.contribution.entity.Contribution;

public interface ContributionRepository extends JpaRepository<Contribution, UUID> {
    List<Contribution> findByEmployeeIdOrderByContributionMonthDesc(UUID employeeId);
    Optional<Contribution> findByEmployeeIdAndContributionMonth(UUID employeeId, String contributionMonth);
}
