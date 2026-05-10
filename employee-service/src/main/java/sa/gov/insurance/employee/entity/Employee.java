package sa.gov.insurance.employee.entity;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.Instant;
import java.util.UUID;
import lombok.*;

@Getter @Setter @Builder @NoArgsConstructor @AllArgsConstructor
@Entity @Table(name = "employees", indexes = @Index(name = "idx_employee_national_id", columnList = "nationalId", unique = true))
public class Employee {
    @Id @GeneratedValue(strategy = GenerationType.UUID)
    private UUID id;
    @Column(nullable = false, unique = true, length = 20)
    private String nationalId;
    @Column(nullable = false, length = 160)
    private String fullName;
    @Column(nullable = false)
    private UUID employerId;
    @Column(nullable = false, precision = 14, scale = 2)
    private BigDecimal monthlySalary;
    @Enumerated(EnumType.STRING) @Column(nullable = false)
    private EmployeeStatus status;
    @Column(nullable = false)
    private Instant createdAt;
}
