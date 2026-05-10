package sa.gov.insurance.employer.entity;

import jakarta.persistence.*;
import java.time.Instant;
import java.util.UUID;
import lombok.*;

@Getter @Setter @Builder @NoArgsConstructor @AllArgsConstructor
@Entity @Table(name = "employers", indexes = @Index(name = "idx_employer_registration_number", columnList = "registrationNumber", unique = true))
public class Employer {
    @Id @GeneratedValue(strategy = GenerationType.UUID)
    private UUID id;
    @Column(nullable = false, unique = true, length = 30)
    private String registrationNumber;
    @Column(nullable = false, length = 180)
    private String legalName;
    @Column(nullable = false, length = 120)
    private String sector;
    @Enumerated(EnumType.STRING) @Column(nullable = false)
    private EmployerStatus status;
    @Column(nullable = false)
    private Instant createdAt;
}
