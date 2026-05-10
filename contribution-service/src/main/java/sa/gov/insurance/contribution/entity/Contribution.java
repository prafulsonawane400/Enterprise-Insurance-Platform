package sa.gov.insurance.contribution.entity;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.Instant;
import java.time.YearMonth;
import java.util.UUID;
import lombok.*;

@Getter @Setter @Builder @NoArgsConstructor @AllArgsConstructor
@Entity @Table(name = "contributions", indexes = @Index(name = "idx_contribution_employee_month", columnList = "employeeId,contributionMonth", unique = true))
public class Contribution {
    @Id @GeneratedValue(strategy = GenerationType.UUID)
    private UUID id;
    @Column(nullable = false)
    private UUID employeeId;
    @Column(nullable = false)
    private UUID employerId;
    @Column(nullable = false, length = 7)
    private String contributionMonth;
    @Column(nullable = false, precision = 14, scale = 2)
    private BigDecimal salary;
    @Column(nullable = false, precision = 14, scale = 2)
    private BigDecimal employeeContribution;
    @Column(nullable = false, precision = 14, scale = 2)
    private BigDecimal employerContribution;
    @Column(nullable = false, precision = 14, scale = 2)
    private BigDecimal totalContribution;
    @Column(nullable = false)
    private Instant calculatedAt;

    public YearMonth month() {
        return YearMonth.parse(contributionMonth);
    }
}
