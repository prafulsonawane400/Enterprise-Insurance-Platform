from pathlib import Path
from textwrap import dedent

ROOT = Path(__file__).resolve().parents[1]


def write(path: str, content: str) -> None:
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(dedent(content).lstrip(), encoding="utf-8")


root_pom_modules = [
    "common-lib",
    "config-server",
    "api-gateway",
    "identity-service",
    "employee-service",
    "employer-service",
    "contribution-service",
    "batch-service",
    "notification-service",
    "integration-service",
]

write("pom.xml", f"""
    <?xml version="1.0" encoding="UTF-8"?>
    <project xmlns="http://maven.apache.org/POM/4.0.0"
             xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
             xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 https://maven.apache.org/xsd/maven-4.0.0.xsd">
        <modelVersion>4.0.0</modelVersion>
        <groupId>sa.gov.insurance</groupId>
        <artifactId>enterprise-insurance-platform</artifactId>
        <version>1.0.0-SNAPSHOT</version>
        <packaging>pom</packaging>
        <name>Enterprise Insurance Platform</name>

        <modules>
            {''.join(f'<module>{m}</module>' for m in root_pom_modules)}
        </modules>

        <properties>
            <java.version>21</java.version>
            <spring-boot.version>3.3.5</spring-boot.version>
            <spring-cloud.version>2023.0.3</spring-cloud.version>
            <mapstruct.version>1.6.2</mapstruct.version>
            <lombok.version>1.18.42</lombok.version>
            <testcontainers.version>1.20.2</testcontainers.version>
            <maven.compiler.release>21</maven.compiler.release>
            <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
        </properties>

        <dependencyManagement>
            <dependencies>
                <dependency>
                    <groupId>org.springframework.boot</groupId>
                    <artifactId>spring-boot-dependencies</artifactId>
                    <version>${{spring-boot.version}}</version>
                    <type>pom</type>
                    <scope>import</scope>
                </dependency>
                <dependency>
                    <groupId>org.springframework.cloud</groupId>
                    <artifactId>spring-cloud-dependencies</artifactId>
                    <version>${{spring-cloud.version}}</version>
                    <type>pom</type>
                    <scope>import</scope>
                </dependency>
                <dependency>
                    <groupId>org.testcontainers</groupId>
                    <artifactId>testcontainers-bom</artifactId>
                    <version>${{testcontainers.version}}</version>
                    <type>pom</type>
                    <scope>import</scope>
                </dependency>
            </dependencies>
        </dependencyManagement>

        <build>
            <pluginManagement>
                <plugins>
                    <plugin>
                        <groupId>org.apache.maven.plugins</groupId>
                        <artifactId>maven-compiler-plugin</artifactId>
                        <version>3.13.0</version>
                        <configuration>
                            <release>${{java.version}}</release>
                            <annotationProcessorPaths>
                                <path>
                                    <groupId>org.projectlombok</groupId>
                                    <artifactId>lombok</artifactId>
                                    <version>${{lombok.version}}</version>
                                </path>
                                <path>
                                    <groupId>org.mapstruct</groupId>
                                    <artifactId>mapstruct-processor</artifactId>
                                    <version>${{mapstruct.version}}</version>
                                </path>
                            </annotationProcessorPaths>
                        </configuration>
                    </plugin>
                    <plugin>
                        <groupId>org.springframework.boot</groupId>
                        <artifactId>spring-boot-maven-plugin</artifactId>
                        <version>${{spring-boot.version}}</version>
                    </plugin>
                    <plugin>
                        <groupId>org.apache.maven.plugins</groupId>
                        <artifactId>maven-surefire-plugin</artifactId>
                        <version>3.5.2</version>
                        <configuration>
                            <argLine>-Dnet.bytebuddy.experimental=true</argLine>
                        </configuration>
                    </plugin>
                </plugins>
            </pluginManagement>
        </build>
    </project>
""")

common_deps = """
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-web</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-validation</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-actuator</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-security</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-oauth2-resource-server</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-data-jpa</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.kafka</groupId>
            <artifactId>spring-kafka</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springdoc</groupId>
            <artifactId>springdoc-openapi-starter-webmvc-ui</artifactId>
            <version>2.6.0</version>
        </dependency>
        <dependency>
            <groupId>io.micrometer</groupId>
            <artifactId>micrometer-registry-prometheus</artifactId>
        </dependency>
        <dependency>
            <groupId>io.micrometer</groupId>
            <artifactId>micrometer-tracing-bridge-otel</artifactId>
        </dependency>
        <dependency>
            <groupId>io.opentelemetry</groupId>
            <artifactId>opentelemetry-exporter-otlp</artifactId>
        </dependency>
        <dependency>
            <groupId>org.postgresql</groupId>
            <artifactId>postgresql</artifactId>
            <scope>runtime</scope>
        </dependency>
        <dependency>
            <groupId>org.mapstruct</groupId>
            <artifactId>mapstruct</artifactId>
            <version>${mapstruct.version}</version>
        </dependency>
        <dependency>
            <groupId>org.projectlombok</groupId>
            <artifactId>lombok</artifactId>
            <version>${lombok.version}</version>
            <optional>true</optional>
        </dependency>
"""


def boot_pom(module: str, artifact: str, extra_deps: str = "", gateway: bool = False) -> str:
    deps = common_deps if not gateway else """
        <dependency>
            <groupId>org.springframework.cloud</groupId>
            <artifactId>spring-cloud-starter-gateway</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-webflux</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-security</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-oauth2-resource-server</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-actuator</artifactId>
        </dependency>
        <dependency>
            <groupId>io.micrometer</groupId>
            <artifactId>micrometer-registry-prometheus</artifactId>
        </dependency>
"""
    return f"""
        <?xml version="1.0" encoding="UTF-8"?>
        <project xmlns="http://maven.apache.org/POM/4.0.0"
                 xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
                 xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 https://maven.apache.org/xsd/maven-4.0.0.xsd">
            <modelVersion>4.0.0</modelVersion>
            <parent>
                <groupId>sa.gov.insurance</groupId>
                <artifactId>enterprise-insurance-platform</artifactId>
                <version>1.0.0-SNAPSHOT</version>
            </parent>
            <artifactId>{artifact}</artifactId>
            <name>{module}</name>
            <dependencies>
                {'' if gateway else '''
                <dependency>
                    <groupId>sa.gov.insurance</groupId>
                    <artifactId>common-lib</artifactId>
                    <version>${project.version}</version>
                </dependency>
                '''}
                {deps}
                {extra_deps}
                <dependency>
                    <groupId>org.springframework.boot</groupId>
                    <artifactId>spring-boot-starter-test</artifactId>
                    <scope>test</scope>
                </dependency>
                <dependency>
                    <groupId>org.springframework.security</groupId>
                    <artifactId>spring-security-test</artifactId>
                    <scope>test</scope>
                </dependency>
                <dependency>
                    <groupId>org.testcontainers</groupId>
                    <artifactId>junit-jupiter</artifactId>
                    <scope>test</scope>
                </dependency>
                <dependency>
                    <groupId>org.testcontainers</groupId>
                    <artifactId>postgresql</artifactId>
                    <scope>test</scope>
                </dependency>
                <dependency>
                    <groupId>com.h2database</groupId>
                    <artifactId>h2</artifactId>
                    <scope>test</scope>
                </dependency>
            </dependencies>
            <build>
                <plugins>
                    <plugin>
                        <groupId>org.springframework.boot</groupId>
                        <artifactId>spring-boot-maven-plugin</artifactId>
                    </plugin>
                </plugins>
            </build>
        </project>
    """


write("common-lib/pom.xml", """
    <?xml version="1.0" encoding="UTF-8"?>
    <project xmlns="http://maven.apache.org/POM/4.0.0"
             xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
             xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 https://maven.apache.org/xsd/maven-4.0.0.xsd">
        <modelVersion>4.0.0</modelVersion>
        <parent>
            <groupId>sa.gov.insurance</groupId>
            <artifactId>enterprise-insurance-platform</artifactId>
            <version>1.0.0-SNAPSHOT</version>
        </parent>
        <artifactId>common-lib</artifactId>
        <dependencies>
            <dependency>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-starter-web</artifactId>
            </dependency>
            <dependency>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-starter-validation</artifactId>
            </dependency>
            <dependency>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-starter-security</artifactId>
            </dependency>
            <dependency>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-starter-oauth2-resource-server</artifactId>
            </dependency>
            <dependency>
                <groupId>org.projectlombok</groupId>
                <artifactId>lombok</artifactId>
                <version>${lombok.version}</version>
                <optional>true</optional>
            </dependency>
        </dependencies>
    </project>
""")

write("common-lib/src/main/java/sa/gov/insurance/common/api/ApiResponse.java", """
    package sa.gov.insurance.common.api;

    import java.time.Instant;
    import lombok.Builder;

    @Builder
    public record ApiResponse<T>(boolean success, String message, T data, Instant timestamp) {
        public static <T> ApiResponse<T> ok(String message, T data) {
            return ApiResponse.<T>builder().success(true).message(message).data(data).timestamp(Instant.now()).build();
        }
    }
""")

write("common-lib/src/main/java/sa/gov/insurance/common/event/ContributionCalculatedEvent.java", """
    package sa.gov.insurance.common.event;

    import java.math.BigDecimal;
    import java.time.Instant;
    import java.time.YearMonth;
    import java.util.UUID;

    public record ContributionCalculatedEvent(
            UUID contributionId,
            UUID employeeId,
            UUID employerId,
            YearMonth contributionMonth,
            BigDecimal salary,
            BigDecimal employeeContribution,
            BigDecimal employerContribution,
            BigDecimal totalContribution,
            Instant occurredAt) {
    }
""")

write("common-lib/src/main/java/sa/gov/insurance/common/exception/ErrorResponse.java", """
    package sa.gov.insurance.common.exception;

    import java.time.Instant;
    import java.util.List;

    public record ErrorResponse(String code, String message, String path, Instant timestamp, List<String> details) {
    }
""")

write("common-lib/src/main/java/sa/gov/insurance/common/exception/BusinessException.java", """
    package sa.gov.insurance.common.exception;

    public class BusinessException extends RuntimeException {
        private final String code;

        public BusinessException(String code, String message) {
            super(message);
            this.code = code;
        }

        public String code() {
            return code;
        }
    }
""")

write("common-lib/src/main/java/sa/gov/insurance/common/exception/GlobalExceptionHandler.java", """
    package sa.gov.insurance.common.exception;

    import jakarta.servlet.http.HttpServletRequest;
    import java.time.Instant;
    import java.util.List;
    import org.springframework.http.HttpStatus;
    import org.springframework.http.ResponseEntity;
    import org.springframework.web.bind.MethodArgumentNotValidException;
    import org.springframework.web.bind.annotation.ExceptionHandler;
    import org.springframework.web.bind.annotation.RestControllerAdvice;

    @RestControllerAdvice
    public class GlobalExceptionHandler {

        @ExceptionHandler(BusinessException.class)
        ResponseEntity<ErrorResponse> handleBusiness(BusinessException ex, HttpServletRequest request) {
            return ResponseEntity.status(HttpStatus.UNPROCESSABLE_ENTITY)
                    .body(new ErrorResponse(ex.code(), ex.getMessage(), request.getRequestURI(), Instant.now(), List.of()));
        }

        @ExceptionHandler(MethodArgumentNotValidException.class)
        ResponseEntity<ErrorResponse> handleValidation(MethodArgumentNotValidException ex, HttpServletRequest request) {
            var details = ex.getBindingResult().getFieldErrors().stream()
                    .map(error -> error.getField() + ": " + error.getDefaultMessage())
                    .toList();
            return ResponseEntity.badRequest()
                    .body(new ErrorResponse("VALIDATION_ERROR", "Request validation failed", request.getRequestURI(), Instant.now(), details));
        }

        @ExceptionHandler(Exception.class)
        ResponseEntity<ErrorResponse> handleUnexpected(Exception ex, HttpServletRequest request) {
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)
                    .body(new ErrorResponse("INTERNAL_ERROR", "Unexpected service error", request.getRequestURI(), Instant.now(), List.of(ex.getMessage())));
        }
    }
""")

write("common-lib/src/main/java/sa/gov/insurance/common/security/JwtSecurityConfigSupport.java", """
    package sa.gov.insurance.common.security;

    import java.util.Collection;
    import java.util.Map;
    import java.util.stream.Stream;
    import org.springframework.core.convert.converter.Converter;
    import org.springframework.security.authentication.AbstractAuthenticationToken;
    import org.springframework.security.config.Customizer;
    import org.springframework.security.config.annotation.method.configuration.EnableMethodSecurity;
    import org.springframework.security.config.annotation.web.builders.HttpSecurity;
    import org.springframework.security.oauth2.jwt.Jwt;
    import org.springframework.security.oauth2.server.resource.authentication.JwtAuthenticationConverter;
    import org.springframework.security.oauth2.server.resource.authentication.JwtGrantedAuthoritiesConverter;
    import org.springframework.security.web.SecurityFilterChain;

    @EnableMethodSecurity
    public abstract class JwtSecurityConfigSupport {

        protected SecurityFilterChain resourceServer(HttpSecurity http) throws Exception {
            http.csrf(csrf -> csrf.disable())
                    .authorizeHttpRequests(auth -> auth
                            .requestMatchers("/actuator/**", "/v3/api-docs/**", "/swagger-ui/**", "/swagger-ui.html").permitAll()
                            .anyRequest().authenticated())
                    .oauth2ResourceServer(oauth2 -> oauth2.jwt(jwt -> jwt.jwtAuthenticationConverter(jwtAuthenticationConverter())))
                    .httpBasic(Customizer.withDefaults());
            return http.build();
        }

        protected Converter<Jwt, ? extends AbstractAuthenticationToken> jwtAuthenticationConverter() {
            var scopes = new JwtGrantedAuthoritiesConverter();
            var converter = new JwtAuthenticationConverter();
            converter.setJwtGrantedAuthoritiesConverter(jwt -> Stream.concat(
                    scopes.convert(jwt).stream(),
                    keycloakRoles(jwt).stream()).toList());
            return converter;
        }

        @SuppressWarnings("unchecked")
        private Collection<org.springframework.security.core.GrantedAuthority> keycloakRoles(Jwt jwt) {
            Map<String, Object> realmAccess = jwt.getClaim("realm_access");
            if (realmAccess == null || !realmAccess.containsKey("roles")) {
                return java.util.List.of();
            }
            return ((Collection<String>) realmAccess.get("roles")).stream()
                    .map(role -> role.startsWith("ROLE_") ? role : "ROLE_" + role.toUpperCase())
                    .map(org.springframework.security.core.authority.SimpleGrantedAuthority::new)
                    .map(org.springframework.security.core.GrantedAuthority.class::cast)
                    .toList();
        }
    }
""")


services = {
    "employee-service": ("employee-service", "EmployeeServiceApplication", "employee", 8081),
    "employer-service": ("employer-service", "EmployerServiceApplication", "employer", 8082),
    "contribution-service": ("contribution-service", "ContributionServiceApplication", "contribution", 8083),
    "batch-service": ("batch-service", "BatchServiceApplication", "batch", 8084),
    "notification-service": ("notification-service", "NotificationServiceApplication", "notification", 8085),
    "identity-service": ("identity-service", "IdentityServiceApplication", "identity", 8086),
    "integration-service": ("integration-service", "IntegrationServiceApplication", "integration", 8087),
}

for module, (_, app, pkg, port) in services.items():
    extra = ""
    if module == "batch-service":
        extra += """
            <dependency>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-starter-batch</artifactId>
            </dependency>
        """
    if module == "integration-service":
        extra += """
            <dependency>
                <groupId>org.apache.camel.springboot</groupId>
                <artifactId>camel-spring-boot-starter</artifactId>
                <version>4.8.1</version>
            </dependency>
            <dependency>
                <groupId>org.apache.camel.springboot</groupId>
                <artifactId>camel-jackson-starter</artifactId>
                <version>4.8.1</version>
            </dependency>
            <dependency>
                <groupId>org.apache.camel.springboot</groupId>
                <artifactId>camel-kafka-starter</artifactId>
                <version>4.8.1</version>
            </dependency>
            <dependency>
                <groupId>org.apache.camel.springboot</groupId>
                <artifactId>camel-platform-http-starter</artifactId>
                <version>4.8.1</version>
            </dependency>
        """
    write(f"{module}/pom.xml", boot_pom(module, module, extra))
    write(f"{module}/src/main/java/sa/gov/insurance/{pkg}/{app}.java", f"""
        package sa.gov.insurance.{pkg};

        import org.springframework.boot.SpringApplication;
        import org.springframework.boot.autoconfigure.SpringBootApplication;

        @SpringBootApplication(scanBasePackages = "sa.gov.insurance")
        public class {app} {{
            public static void main(String[] args) {{
                SpringApplication.run({app}.class, args);
            }}
        }}
    """)
    write(f"{module}/src/main/java/sa/gov/insurance/{pkg}/config/SecurityConfig.java", f"""
        package sa.gov.insurance.{pkg}.config;

        import org.springframework.context.annotation.Bean;
        import org.springframework.context.annotation.Configuration;
        import org.springframework.security.config.annotation.web.builders.HttpSecurity;
        import org.springframework.security.web.SecurityFilterChain;
        import sa.gov.insurance.common.security.JwtSecurityConfigSupport;

        @Configuration
        public class SecurityConfig extends JwtSecurityConfigSupport {{
            @Bean
            SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {{
                return resourceServer(http);
            }}
        }}
    """)
    write(f"{module}/src/main/resources/application.yml", f"""
        server:
          port: {port}
        spring:
          application:
            name: {module}
          datasource:
            url: jdbc:postgresql://${{POSTGRES_HOST:localhost}}:5432/${{POSTGRES_DB:insurance}}
            username: ${{POSTGRES_USER:insurance}}
            password: ${{POSTGRES_PASSWORD:insurance}}
          jpa:
            hibernate:
              ddl-auto: update
            open-in-view: false
          kafka:
            bootstrap-servers: ${{KAFKA_BOOTSTRAP_SERVERS:localhost:9092}}
          batch:
            job:
              enabled: false
            jdbc:
              initialize-schema: always
          security:
            oauth2:
              resourceserver:
                jwt:
                  issuer-uri: ${{KEYCLOAK_ISSUER_URI:http://localhost:8080/realms/insurance}}
        management:
          endpoints:
            web:
              exposure:
                include: health,info,prometheus,metrics
          endpoint:
            health:
              probes:
                enabled: true
          tracing:
            sampling:
              probability: 1.0
          otlp:
            tracing:
              endpoint: ${{OTEL_EXPORTER_OTLP_ENDPOINT:http://localhost:4318/v1/traces}}
        logging:
          pattern:
            console: >-
              {{"ts":"%d{{yyyy-MM-dd HH:mm:ss.SSS}}","level":"%p","service":"{module}","trace":"%X{{traceId:-}}","span":"%X{{spanId:-}}","logger":"%c","msg":"%m"}}%n
    """)
    write(f"{module}/src/test/resources/application-test.yml", """
        spring:
          datasource:
            url: jdbc:h2:mem:insurance;MODE=PostgreSQL;DATABASE_TO_LOWER=TRUE;DB_CLOSE_DELAY=-1
            username: sa
            password:
            driver-class-name: org.h2.Driver
          jpa:
            hibernate:
              ddl-auto: create-drop
          batch:
            job:
              enabled: false
            jdbc:
              initialize-schema: always
          kafka:
            bootstrap-servers: localhost:9092
          security:
            oauth2:
              resourceserver:
                jwt:
                  issuer-uri: http://localhost:8080/realms/test
    """)
    write(f"{module}/Dockerfile", f"""
        FROM eclipse-temurin:21-jre-alpine
        WORKDIR /app
        COPY target/{module}-1.0.0-SNAPSHOT.jar app.jar
        EXPOSE {port}
        ENTRYPOINT ["java","-jar","/app/app.jar"]
    """)


write("employee-service/src/main/java/sa/gov/insurance/employee/entity/Employee.java", """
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
""")
write("employee-service/src/main/java/sa/gov/insurance/employee/entity/EmployeeStatus.java", "package sa.gov.insurance.employee.entity;\n\npublic enum EmployeeStatus { ACTIVE, SUSPENDED, TERMINATED }\n")
write("employee-service/src/main/java/sa/gov/insurance/employee/dto/RegisterEmployeeRequest.java", """
    package sa.gov.insurance.employee.dto;

    import jakarta.validation.constraints.*;
    import java.math.BigDecimal;
    import java.util.UUID;

    public record RegisterEmployeeRequest(
            @NotBlank @Pattern(regexp = "^[12][0-9]{9}$") String nationalId,
            @NotBlank @Size(max = 160) String fullName,
            @NotNull UUID employerId,
            @NotNull @DecimalMin("1500.00") BigDecimal monthlySalary) {
    }
""")
write("employee-service/src/main/java/sa/gov/insurance/employee/dto/EmployeeResponse.java", """
    package sa.gov.insurance.employee.dto;

    import java.math.BigDecimal;
    import java.time.Instant;
    import java.util.UUID;
    import sa.gov.insurance.employee.entity.EmployeeStatus;

    public record EmployeeResponse(UUID id, String nationalId, String fullName, UUID employerId, BigDecimal monthlySalary, EmployeeStatus status, Instant createdAt) {
    }
""")
write("employee-service/src/main/java/sa/gov/insurance/employee/repository/EmployeeRepository.java", """
    package sa.gov.insurance.employee.repository;

    import java.util.Optional;
    import java.util.UUID;
    import org.springframework.data.jpa.repository.JpaRepository;
    import sa.gov.insurance.employee.entity.Employee;

    public interface EmployeeRepository extends JpaRepository<Employee, UUID> {
        Optional<Employee> findByNationalId(String nationalId);
    }
""")
write("employee-service/src/main/java/sa/gov/insurance/employee/service/EmployeeMapper.java", """
    package sa.gov.insurance.employee.service;

    import org.mapstruct.Mapper;
    import org.mapstruct.Mapping;
    import sa.gov.insurance.employee.dto.EmployeeResponse;
    import sa.gov.insurance.employee.dto.RegisterEmployeeRequest;
    import sa.gov.insurance.employee.entity.Employee;

    @Mapper(componentModel = "spring")
    public interface EmployeeMapper {
        @Mapping(target = "id", ignore = true)
        @Mapping(target = "status", constant = "ACTIVE")
        @Mapping(target = "createdAt", expression = "java(java.time.Instant.now())")
        Employee toEntity(RegisterEmployeeRequest request);
        EmployeeResponse toResponse(Employee employee);
    }
""")
write("employee-service/src/main/java/sa/gov/insurance/employee/service/EmployeeService.java", """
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
""")
write("employee-service/src/main/java/sa/gov/insurance/employee/controller/EmployeeController.java", """
    package sa.gov.insurance.employee.controller;

    import jakarta.validation.Valid;
    import java.util.List;
    import java.util.UUID;
    import lombok.RequiredArgsConstructor;
    import org.springframework.http.HttpStatus;
    import org.springframework.security.access.prepost.PreAuthorize;
    import org.springframework.web.bind.annotation.*;
    import sa.gov.insurance.common.api.ApiResponse;
    import sa.gov.insurance.employee.dto.EmployeeResponse;
    import sa.gov.insurance.employee.dto.RegisterEmployeeRequest;
    import sa.gov.insurance.employee.service.EmployeeService;

    @RestController @RequestMapping("/api/v1/employees") @RequiredArgsConstructor
    public class EmployeeController {
        private final EmployeeService service;

        @PostMapping @ResponseStatus(HttpStatus.CREATED)
        @PreAuthorize("hasAnyRole('ADMIN','EMPLOYER')")
        ApiResponse<EmployeeResponse> register(@Valid @RequestBody RegisterEmployeeRequest request) {
            return ApiResponse.ok("Employee registered", service.register(request));
        }

        @GetMapping("/{id}")
        @PreAuthorize("hasAnyRole('ADMIN','EMPLOYER','EMPLOYEE')")
        ApiResponse<EmployeeResponse> find(@PathVariable UUID id) {
            return ApiResponse.ok("Employee found", service.find(id));
        }

        @GetMapping
        @PreAuthorize("hasAnyRole('ADMIN','EMPLOYER')")
        ApiResponse<List<EmployeeResponse>> list() {
            return ApiResponse.ok("Employees listed", service.list());
        }
    }
""")

write("employer-service/src/main/java/sa/gov/insurance/employer/entity/Employer.java", """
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
""")
write("employer-service/src/main/java/sa/gov/insurance/employer/entity/EmployerStatus.java", "package sa.gov.insurance.employer.entity;\n\npublic enum EmployerStatus { ACTIVE, SUSPENDED }\n")
write("employer-service/src/main/java/sa/gov/insurance/employer/dto/RegisterEmployerRequest.java", """
    package sa.gov.insurance.employer.dto;

    import jakarta.validation.constraints.NotBlank;
    import jakarta.validation.constraints.Size;

    public record RegisterEmployerRequest(@NotBlank @Size(max = 30) String registrationNumber, @NotBlank @Size(max = 180) String legalName, @NotBlank @Size(max = 120) String sector) {
    }
""")
write("employer-service/src/main/java/sa/gov/insurance/employer/dto/EmployerResponse.java", """
    package sa.gov.insurance.employer.dto;

    import java.time.Instant;
    import java.util.UUID;
    import sa.gov.insurance.employer.entity.EmployerStatus;

    public record EmployerResponse(UUID id, String registrationNumber, String legalName, String sector, EmployerStatus status, Instant createdAt) {
    }
""")
write("employer-service/src/main/java/sa/gov/insurance/employer/repository/EmployerRepository.java", """
    package sa.gov.insurance.employer.repository;

    import java.util.Optional;
    import java.util.UUID;
    import org.springframework.data.jpa.repository.JpaRepository;
    import sa.gov.insurance.employer.entity.Employer;

    public interface EmployerRepository extends JpaRepository<Employer, UUID> {
        Optional<Employer> findByRegistrationNumber(String registrationNumber);
    }
""")
write("employer-service/src/main/java/sa/gov/insurance/employer/service/EmployerMapper.java", """
    package sa.gov.insurance.employer.service;

    import org.mapstruct.Mapper;
    import org.mapstruct.Mapping;
    import sa.gov.insurance.employer.dto.EmployerResponse;
    import sa.gov.insurance.employer.dto.RegisterEmployerRequest;
    import sa.gov.insurance.employer.entity.Employer;

    @Mapper(componentModel = "spring")
    public interface EmployerMapper {
        @Mapping(target = "id", ignore = true)
        @Mapping(target = "status", constant = "ACTIVE")
        @Mapping(target = "createdAt", expression = "java(java.time.Instant.now())")
        Employer toEntity(RegisterEmployerRequest request);
        EmployerResponse toResponse(Employer employer);
    }
""")
write("employer-service/src/main/java/sa/gov/insurance/employer/service/EmployerService.java", """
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
""")
write("employer-service/src/main/java/sa/gov/insurance/employer/controller/EmployerController.java", """
    package sa.gov.insurance.employer.controller;

    import jakarta.validation.Valid;
    import java.util.List;
    import java.util.UUID;
    import lombok.RequiredArgsConstructor;
    import org.springframework.http.HttpStatus;
    import org.springframework.security.access.prepost.PreAuthorize;
    import org.springframework.web.bind.annotation.*;
    import sa.gov.insurance.common.api.ApiResponse;
    import sa.gov.insurance.employer.dto.EmployerResponse;
    import sa.gov.insurance.employer.dto.RegisterEmployerRequest;
    import sa.gov.insurance.employer.service.EmployerService;

    @RestController @RequestMapping("/api/v1/employers") @RequiredArgsConstructor
    public class EmployerController {
        private final EmployerService service;

        @PostMapping @ResponseStatus(HttpStatus.CREATED)
        @PreAuthorize("hasRole('ADMIN')")
        ApiResponse<EmployerResponse> register(@Valid @RequestBody RegisterEmployerRequest request) {
            return ApiResponse.ok("Employer registered", service.register(request));
        }

        @GetMapping("/{id}") @PreAuthorize("hasAnyRole('ADMIN','EMPLOYER')")
        ApiResponse<EmployerResponse> find(@PathVariable UUID id) {
            return ApiResponse.ok("Employer found", service.find(id));
        }

        @GetMapping @PreAuthorize("hasRole('ADMIN')")
        ApiResponse<List<EmployerResponse>> list() {
            return ApiResponse.ok("Employers listed", service.list());
        }
    }
""")

write("contribution-service/src/main/java/sa/gov/insurance/contribution/entity/Contribution.java", """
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
""")
write("contribution-service/src/main/java/sa/gov/insurance/contribution/dto/CalculateContributionRequest.java", """
    package sa.gov.insurance.contribution.dto;

    import jakarta.validation.constraints.DecimalMin;
    import jakarta.validation.constraints.NotNull;
    import java.math.BigDecimal;
    import java.time.YearMonth;
    import java.util.UUID;

    public record CalculateContributionRequest(@NotNull UUID employeeId, @NotNull UUID employerId, @NotNull YearMonth contributionMonth, @NotNull @DecimalMin("0.00") BigDecimal salary) {
    }
""")
write("contribution-service/src/main/java/sa/gov/insurance/contribution/dto/ContributionResponse.java", """
    package sa.gov.insurance.contribution.dto;

    import java.math.BigDecimal;
    import java.time.Instant;
    import java.time.YearMonth;
    import java.util.UUID;

    public record ContributionResponse(UUID id, UUID employeeId, UUID employerId, YearMonth contributionMonth, BigDecimal salary, BigDecimal employeeContribution, BigDecimal employerContribution, BigDecimal totalContribution, Instant calculatedAt) {
    }
""")
write("contribution-service/src/main/java/sa/gov/insurance/contribution/repository/ContributionRepository.java", """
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
""")
write("contribution-service/src/main/java/sa/gov/insurance/contribution/service/ContributionMapper.java", """
    package sa.gov.insurance.contribution.service;

    import org.mapstruct.Mapper;
    import org.mapstruct.Mapping;
    import sa.gov.insurance.contribution.dto.ContributionResponse;
    import sa.gov.insurance.contribution.entity.Contribution;

    @Mapper(componentModel = "spring")
    public interface ContributionMapper {
        @Mapping(target = "contributionMonth", expression = "java(contribution.month())")
        ContributionResponse toResponse(Contribution contribution);
    }
""")
write("contribution-service/src/main/java/sa/gov/insurance/contribution/service/ContributionService.java", """
    package sa.gov.insurance.contribution.service;

    import java.math.BigDecimal;
    import java.math.RoundingMode;
    import java.time.Instant;
    import java.util.List;
    import java.util.UUID;
    import lombok.RequiredArgsConstructor;
    import lombok.extern.slf4j.Slf4j;
    import org.springframework.kafka.core.KafkaTemplate;
    import org.springframework.stereotype.Service;
    import org.springframework.transaction.annotation.Transactional;
    import sa.gov.insurance.common.event.ContributionCalculatedEvent;
    import sa.gov.insurance.common.exception.BusinessException;
    import sa.gov.insurance.contribution.dto.CalculateContributionRequest;
    import sa.gov.insurance.contribution.dto.ContributionResponse;
    import sa.gov.insurance.contribution.entity.Contribution;
    import sa.gov.insurance.contribution.repository.ContributionRepository;

    @Slf4j @Service @RequiredArgsConstructor
    public class ContributionService {
        public static final String TOPIC = "contribution.calculated";
        private static final BigDecimal RATE = new BigDecimal("0.10");
        private final ContributionRepository repository;
        private final ContributionMapper mapper;
        private final KafkaTemplate<String, ContributionCalculatedEvent> kafkaTemplate;

        @Transactional
        public ContributionResponse calculate(CalculateContributionRequest request) {
            var month = request.contributionMonth().toString();
            repository.findByEmployeeIdAndContributionMonth(request.employeeId(), month).ifPresent(existing -> {
                throw new BusinessException("CONTRIBUTION_EXISTS", "Contribution already calculated for employee and month");
            });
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
""")
write("contribution-service/src/main/java/sa/gov/insurance/contribution/config/KafkaProducerConfig.java", """
    package sa.gov.insurance.contribution.config;

    import org.springframework.context.annotation.Bean;
    import org.springframework.context.annotation.Configuration;
    import org.springframework.kafka.support.serializer.JsonSerializer;
    import org.springframework.boot.autoconfigure.kafka.DefaultKafkaProducerFactoryCustomizer;

    @Configuration
    public class KafkaProducerConfig {
        @Bean
        DefaultKafkaProducerFactoryCustomizer jsonProducerCustomizer() {
            return producerFactory -> producerFactory.updateConfigs(java.util.Map.of(JsonSerializer.ADD_TYPE_INFO_HEADERS, false));
        }
    }
""")
write("contribution-service/src/main/java/sa/gov/insurance/contribution/controller/ContributionController.java", """
    package sa.gov.insurance.contribution.controller;

    import jakarta.validation.Valid;
    import java.util.List;
    import java.util.UUID;
    import lombok.RequiredArgsConstructor;
    import org.springframework.http.HttpStatus;
    import org.springframework.security.access.prepost.PreAuthorize;
    import org.springframework.web.bind.annotation.*;
    import sa.gov.insurance.common.api.ApiResponse;
    import sa.gov.insurance.contribution.dto.CalculateContributionRequest;
    import sa.gov.insurance.contribution.dto.ContributionResponse;
    import sa.gov.insurance.contribution.service.ContributionService;

    @RestController @RequestMapping("/api/v1/contributions") @RequiredArgsConstructor
    public class ContributionController {
        private final ContributionService service;

        @PostMapping("/calculate") @ResponseStatus(HttpStatus.CREATED)
        @PreAuthorize("hasAnyRole('ADMIN','EMPLOYER')")
        ApiResponse<ContributionResponse> calculate(@Valid @RequestBody CalculateContributionRequest request) {
            return ApiResponse.ok("Contribution calculated", service.calculate(request));
        }

        @GetMapping("/employees/{employeeId}")
        @PreAuthorize("hasAnyRole('ADMIN','EMPLOYER','EMPLOYEE')")
        ApiResponse<List<ContributionResponse>> history(@PathVariable UUID employeeId) {
            return ApiResponse.ok("Contribution history", service.history(employeeId));
        }
    }
""")

write("notification-service/src/main/java/sa/gov/insurance/notification/service/ContributionNotificationListener.java", """
    package sa.gov.insurance.notification.service;

    import lombok.extern.slf4j.Slf4j;
    import org.springframework.kafka.annotation.KafkaListener;
    import org.springframework.stereotype.Service;
    import sa.gov.insurance.common.event.ContributionCalculatedEvent;

    @Slf4j @Service
    public class ContributionNotificationListener {
        @KafkaListener(topics = "contribution.calculated", groupId = "notification-service")
        public void onContributionCalculated(ContributionCalculatedEvent event) {
            log.info("notification_event_received employeeId={} employerId={} month={} total={}",
                    event.employeeId(), event.employerId(), event.contributionMonth(), event.totalContribution());
        }
    }
""")
write("notification-service/src/main/java/sa/gov/insurance/notification/config/KafkaConsumerConfig.java", """
    package sa.gov.insurance.notification.config;

    import java.util.Map;
    import org.apache.kafka.clients.consumer.ConsumerConfig;
    import org.springframework.boot.autoconfigure.kafka.DefaultKafkaConsumerFactoryCustomizer;
    import org.springframework.context.annotation.Bean;
    import org.springframework.context.annotation.Configuration;
    import org.springframework.kafka.support.serializer.JsonDeserializer;
    import sa.gov.insurance.common.event.ContributionCalculatedEvent;

    @Configuration
    public class KafkaConsumerConfig {
        @Bean
        DefaultKafkaConsumerFactoryCustomizer consumerCustomizer() {
            return consumerFactory -> consumerFactory.updateConfigs(Map.of(
                    ConsumerConfig.VALUE_DESERIALIZER_CLASS_CONFIG, JsonDeserializer.class,
                    JsonDeserializer.TRUSTED_PACKAGES, "sa.gov.insurance.common.event",
                    JsonDeserializer.VALUE_DEFAULT_TYPE, ContributionCalculatedEvent.class.getName()));
        }
    }
""")

write("identity-service/src/main/java/sa/gov/insurance/identity/dto/UserProvisionRequest.java", """
    package sa.gov.insurance.identity.dto;

    import jakarta.validation.constraints.Email;
    import jakarta.validation.constraints.NotBlank;
    import jakarta.validation.constraints.NotEmpty;
    import java.util.Set;

    public record UserProvisionRequest(@NotBlank String username, @Email String email, @NotEmpty Set<String> roles) {
    }
""")
write("identity-service/src/main/java/sa/gov/insurance/identity/controller/IdentityController.java", """
    package sa.gov.insurance.identity.controller;

    import jakarta.validation.Valid;
    import lombok.RequiredArgsConstructor;
    import org.springframework.security.access.prepost.PreAuthorize;
    import org.springframework.web.bind.annotation.*;
    import sa.gov.insurance.common.api.ApiResponse;
    import sa.gov.insurance.identity.dto.UserProvisionRequest;
    import sa.gov.insurance.identity.service.IdentityProvisioningService;

    @RestController @RequestMapping("/api/v1/identity") @RequiredArgsConstructor
    public class IdentityController {
        private final IdentityProvisioningService service;

        @PostMapping("/users")
        @PreAuthorize("hasRole('ADMIN')")
        ApiResponse<String> provision(@Valid @RequestBody UserProvisionRequest request) {
            return ApiResponse.ok("User provisioning request accepted", service.provisionUser(request));
        }
    }
""")
write("identity-service/src/main/java/sa/gov/insurance/identity/service/IdentityProvisioningService.java", """
    package sa.gov.insurance.identity.service;

    import lombok.extern.slf4j.Slf4j;
    import org.springframework.stereotype.Service;
    import sa.gov.insurance.identity.dto.UserProvisionRequest;

    @Slf4j @Service
    public class IdentityProvisioningService {
        public String provisionUser(UserProvisionRequest request) {
            log.info("keycloak_user_provisioning username={} roles={}", request.username(), request.roles());
            return "Delegated to Keycloak Admin API adapter";
        }
    }
""")

write("batch-service/src/main/java/sa/gov/insurance/batch/config/MonthlyContributionJobConfig.java", """
    package sa.gov.insurance.batch.config;

    import java.math.BigDecimal;
    import java.time.YearMonth;
    import java.util.UUID;
    import lombok.extern.slf4j.Slf4j;
    import org.springframework.batch.core.Job;
    import org.springframework.batch.core.Step;
    import org.springframework.batch.core.job.builder.JobBuilder;
    import org.springframework.batch.core.repository.JobRepository;
    import org.springframework.batch.core.step.builder.StepBuilder;
    import org.springframework.batch.item.ItemProcessor;
    import org.springframework.batch.item.ItemWriter;
    import org.springframework.batch.item.support.ListItemReader;
    import org.springframework.context.annotation.Bean;
    import org.springframework.context.annotation.Configuration;
    import org.springframework.kafka.core.KafkaTemplate;
    import org.springframework.transaction.PlatformTransactionManager;
    import sa.gov.insurance.batch.dto.EmployeeSalaryRecord;
    import sa.gov.insurance.common.event.ContributionCalculatedEvent;

    @Slf4j @Configuration
    public class MonthlyContributionJobConfig {
        @Bean
        Job monthlyContributionJob(JobRepository jobRepository, Step monthlyContributionStep) {
            return new JobBuilder("monthlyContributionJob", jobRepository).start(monthlyContributionStep).build();
        }

        @Bean
        Step monthlyContributionStep(JobRepository jobRepository, PlatformTransactionManager transactionManager,
                                     ItemProcessor<EmployeeSalaryRecord, ContributionCalculatedEvent> processor,
                                     ItemWriter<ContributionCalculatedEvent> writer) {
            return new StepBuilder("monthlyContributionStep", jobRepository)
                    .<EmployeeSalaryRecord, ContributionCalculatedEvent>chunk(100, transactionManager)
                    .reader(new ListItemReader<>(EmployeeSalaryRecord.sample()))
                    .processor(processor)
                    .writer(writer)
                    .build();
        }

        @Bean
        ItemProcessor<EmployeeSalaryRecord, ContributionCalculatedEvent> contributionProcessor() {
            return record -> {
                var amount = record.salary().multiply(new BigDecimal("0.10"));
                return new ContributionCalculatedEvent(UUID.randomUUID(), record.employeeId(), record.employerId(), YearMonth.now().minusMonths(1), record.salary(), amount, amount, amount.add(amount), java.time.Instant.now());
            };
        }

        @Bean
        ItemWriter<ContributionCalculatedEvent> contributionWriter(KafkaTemplate<String, ContributionCalculatedEvent> kafkaTemplate) {
            return chunk -> {
                for (var event : chunk) {
                    kafkaTemplate.send("contribution.calculated", event.employeeId().toString(), event);
                    log.info("monthly_batch_contribution_published employeeId={} month={}", event.employeeId(), event.contributionMonth());
                }
            };
        }
    }
""")
write("batch-service/src/main/java/sa/gov/insurance/batch/dto/EmployeeSalaryRecord.java", """
    package sa.gov.insurance.batch.dto;

    import java.math.BigDecimal;
    import java.util.List;
    import java.util.UUID;

    public record EmployeeSalaryRecord(UUID employeeId, UUID employerId, BigDecimal salary) {
        public static List<EmployeeSalaryRecord> sample() {
            return List.of(new EmployeeSalaryRecord(UUID.fromString("11111111-1111-1111-1111-111111111111"), UUID.fromString("22222222-2222-2222-2222-222222222222"), new BigDecimal("12000.00")));
        }
    }
""")
write("batch-service/src/main/java/sa/gov/insurance/batch/controller/BatchJobController.java", """
    package sa.gov.insurance.batch.controller;

    import java.time.Instant;
    import lombok.RequiredArgsConstructor;
    import org.springframework.batch.core.Job;
    import org.springframework.batch.core.JobParametersBuilder;
    import org.springframework.batch.core.launch.JobLauncher;
    import org.springframework.security.access.prepost.PreAuthorize;
    import org.springframework.web.bind.annotation.*;
    import sa.gov.insurance.common.api.ApiResponse;

    @RestController @RequestMapping("/api/v1/batch") @RequiredArgsConstructor
    public class BatchJobController {
        private final JobLauncher jobLauncher;
        private final Job monthlyContributionJob;

        @PostMapping("/monthly-contributions/run")
        @PreAuthorize("hasRole('ADMIN')")
        ApiResponse<String> run() throws Exception {
            var params = new JobParametersBuilder().addString("triggeredAt", Instant.now().toString()).toJobParameters();
            var execution = jobLauncher.run(monthlyContributionJob, params);
            return ApiResponse.ok("Batch job started", execution.getStatus().name());
        }
    }
""")

write("integration-service/src/main/java/sa/gov/insurance/integration/route/ExternalContributionRoute.java", """
    package sa.gov.insurance.integration.route;

    import org.apache.camel.builder.RouteBuilder;
    import org.springframework.stereotype.Component;

    @Component
    public class ExternalContributionRoute extends RouteBuilder {
        @Override
        public void configure() {
            from("platform-http:/external/contributions?httpMethodRestrict=POST")
                    .routeId("external-contribution-rest-to-kafka")
                    .log("external_contribution_payload_received ${body}")
                    .setHeader("kafka.KEY", simple("${date:now:yyyyMMddHHmmssSSS}"))
                    .to("kafka:external.contribution.received?brokers={{spring.kafka.bootstrap-servers}}");
        }
    }
""")

write("api-gateway/pom.xml", boot_pom("api-gateway", "api-gateway", gateway=True))
write("api-gateway/src/main/java/sa/gov/insurance/gateway/ApiGatewayApplication.java", """
    package sa.gov.insurance.gateway;

    import org.springframework.boot.SpringApplication;
    import org.springframework.boot.autoconfigure.SpringBootApplication;

    @SpringBootApplication
    public class ApiGatewayApplication {
        public static void main(String[] args) {
            SpringApplication.run(ApiGatewayApplication.class, args);
        }
    }
""")
write("api-gateway/src/main/java/sa/gov/insurance/gateway/config/SecurityConfig.java", """
    package sa.gov.insurance.gateway.config;

    import org.springframework.context.annotation.Bean;
    import org.springframework.context.annotation.Configuration;
    import org.springframework.security.config.annotation.web.reactive.EnableWebFluxSecurity;
    import org.springframework.security.config.web.server.ServerHttpSecurity;
    import org.springframework.security.web.server.SecurityWebFilterChain;

    @Configuration @EnableWebFluxSecurity
    public class SecurityConfig {
        @Bean
        SecurityWebFilterChain springSecurityFilterChain(ServerHttpSecurity http) {
            return http.csrf(ServerHttpSecurity.CsrfSpec::disable)
                    .authorizeExchange(exchanges -> exchanges
                            .pathMatchers("/actuator/**").permitAll()
                            .anyExchange().authenticated())
                    .oauth2ResourceServer(oauth2 -> oauth2.jwt(jwt -> {}))
                    .build();
        }
    }
""")
write("api-gateway/src/main/resources/application.yml", """
    server:
      port: 8088
    spring:
      application:
        name: api-gateway
      security:
        oauth2:
          resourceserver:
            jwt:
              issuer-uri: ${KEYCLOAK_ISSUER_URI:http://localhost:8080/realms/insurance}
      cloud:
        gateway:
          default-filters:
            - TokenRelay
            - AddRequestHeader=X-Gateway, apigee-compatible
          routes:
            - id: employee-service
              uri: ${EMPLOYEE_SERVICE_URL:http://localhost:8081}
              predicates: [ Path=/api/v1/employees/** ]
            - id: employer-service
              uri: ${EMPLOYER_SERVICE_URL:http://localhost:8082}
              predicates: [ Path=/api/v1/employers/** ]
            - id: contribution-service
              uri: ${CONTRIBUTION_SERVICE_URL:http://localhost:8083}
              predicates: [ Path=/api/v1/contributions/** ]
            - id: batch-service
              uri: ${BATCH_SERVICE_URL:http://localhost:8084}
              predicates: [ Path=/api/v1/batch/** ]
            - id: identity-service
              uri: ${IDENTITY_SERVICE_URL:http://localhost:8086}
              predicates: [ Path=/api/v1/identity/** ]
    management:
      endpoints:
        web:
          exposure:
            include: health,info,prometheus
""")
write("api-gateway/Dockerfile", """
    FROM eclipse-temurin:21-jre-alpine
    WORKDIR /app
    COPY target/api-gateway-1.0.0-SNAPSHOT.jar app.jar
    EXPOSE 8088
    ENTRYPOINT ["java","-jar","/app/app.jar"]
""")

write("config-server/pom.xml", """
    <?xml version="1.0" encoding="UTF-8"?>
    <project xmlns="http://maven.apache.org/POM/4.0.0"
             xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
             xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 https://maven.apache.org/xsd/maven-4.0.0.xsd">
        <modelVersion>4.0.0</modelVersion>
        <parent>
            <groupId>sa.gov.insurance</groupId>
            <artifactId>enterprise-insurance-platform</artifactId>
            <version>1.0.0-SNAPSHOT</version>
        </parent>
        <artifactId>config-server</artifactId>
        <dependencies>
            <dependency>
                <groupId>org.springframework.cloud</groupId>
                <artifactId>spring-cloud-config-server</artifactId>
            </dependency>
            <dependency>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-starter-actuator</artifactId>
            </dependency>
        </dependencies>
        <build><plugins><plugin><groupId>org.springframework.boot</groupId><artifactId>spring-boot-maven-plugin</artifactId></plugin></plugins></build>
    </project>
""")
write("config-server/src/main/java/sa/gov/insurance/configserver/ConfigServerApplication.java", """
    package sa.gov.insurance.configserver;

    import org.springframework.boot.SpringApplication;
    import org.springframework.boot.autoconfigure.SpringBootApplication;
    import org.springframework.cloud.config.server.EnableConfigServer;

    @EnableConfigServer
    @SpringBootApplication
    public class ConfigServerApplication {
        public static void main(String[] args) {
            SpringApplication.run(ConfigServerApplication.class, args);
        }
    }
""")
write("config-server/src/main/resources/application.yml", """
    server:
      port: 8888
    spring:
      application:
        name: config-server
      cloud:
        config:
          server:
            native:
              search-locations: classpath:/config
      profiles:
        active: native
    management:
      endpoints:
        web:
          exposure:
            include: health,info,prometheus
""")

for module in services.keys():
    app_class = services[module][1]
    pkg = services[module][2]
    write(f"{module}/src/test/java/sa/gov/insurance/{pkg}/{app_class}Tests.java", f"""
        package sa.gov.insurance.{pkg};

        import org.junit.jupiter.api.Test;
        import org.springframework.boot.test.context.SpringBootTest;
        import org.springframework.test.context.ActiveProfiles;

        @SpringBootTest
        @ActiveProfiles("test")
        class {app_class}Tests {{
            @Test
            void contextLoads() {{
            }}
        }}
    """)

write("employee-service/src/test/java/sa/gov/insurance/employee/service/EmployeeServiceTest.java", """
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
""")
write("contribution-service/src/test/java/sa/gov/insurance/contribution/service/ContributionServiceTest.java", """
    package sa.gov.insurance.contribution.service;

    import static org.mockito.ArgumentMatchers.any;
    import static org.mockito.Mockito.*;
    import java.math.BigDecimal;
    import java.time.YearMonth;
    import java.util.Optional;
    import java.util.UUID;
    import org.junit.jupiter.api.Test;
    import org.junit.jupiter.api.extension.ExtendWith;
    import org.mockito.InjectMocks;
    import org.mockito.Mock;
    import org.mockito.junit.jupiter.MockitoExtension;
    import org.springframework.kafka.core.KafkaTemplate;
    import sa.gov.insurance.common.event.ContributionCalculatedEvent;
    import sa.gov.insurance.contribution.dto.CalculateContributionRequest;
    import sa.gov.insurance.contribution.entity.Contribution;
    import sa.gov.insurance.contribution.repository.ContributionRepository;

    @ExtendWith(MockitoExtension.class)
    class ContributionServiceTest {
        @Mock ContributionRepository repository;
        @Mock ContributionMapper mapper;
        @Mock KafkaTemplate<String, ContributionCalculatedEvent> kafkaTemplate;
        @InjectMocks ContributionService service;

        @Test
        void calculateAppliesTenPercentForEmployeeAndEmployer() {
            var request = new CalculateContributionRequest(UUID.randomUUID(), UUID.randomUUID(), YearMonth.of(2026, 4), new BigDecimal("10000.00"));
            when(repository.findByEmployeeIdAndContributionMonth(request.employeeId(), "2026-04")).thenReturn(Optional.empty());
            when(repository.save(any(Contribution.class))).thenAnswer(invocation -> invocation.getArgument(0));
            service.calculate(request);
            verify(repository).save(argThat(c -> c.getEmployeeContribution().compareTo(new BigDecimal("1000.00")) == 0 && c.getTotalContribution().compareTo(new BigDecimal("2000.00")) == 0));
        }
    }
""")

write("docker/docker-compose.yml", """
    services:
      postgres:
        image: postgres:16-alpine
        environment:
          POSTGRES_DB: insurance
          POSTGRES_USER: insurance
          POSTGRES_PASSWORD: insurance
        ports: ["5432:5432"]
      redis:
        image: redis:7-alpine
        ports: ["6379:6379"]
      kafka:
        image: bitnami/kafka:3.7
        environment:
          KAFKA_CFG_NODE_ID: 1
          KAFKA_CFG_PROCESS_ROLES: broker,controller
          KAFKA_CFG_CONTROLLER_QUORUM_VOTERS: 1@kafka:9093
          KAFKA_CFG_LISTENERS: PLAINTEXT://:9092,CONTROLLER://:9093
          KAFKA_CFG_ADVERTISED_LISTENERS: PLAINTEXT://localhost:9092
          KAFKA_CFG_CONTROLLER_LISTENER_NAMES: CONTROLLER
          KAFKA_CFG_AUTO_CREATE_TOPICS_ENABLE: "true"
        ports: ["9092:9092"]
      keycloak:
        image: quay.io/keycloak/keycloak:25.0
        command: start-dev --import-realm
        environment:
          KEYCLOAK_ADMIN: admin
          KEYCLOAK_ADMIN_PASSWORD: admin
        ports: ["8080:8080"]
        volumes:
          - ./keycloak/insurance-realm.json:/opt/keycloak/data/import/insurance-realm.json:ro
      opensearch:
        image: opensearchproject/opensearch:2.16.0
        environment:
          discovery.type: single-node
          plugins.security.disabled: "true"
          OPENSEARCH_INITIAL_ADMIN_PASSWORD: "Admin123!"
        ports: ["9200:9200"]
      jaeger:
        image: jaegertracing/all-in-one:1.57
        ports: ["16686:16686", "4318:4318"]
      prometheus:
        image: prom/prometheus:v2.54.1
        ports: ["9090:9090"]
        volumes:
          - ./observability/prometheus.yml:/etc/prometheus/prometheus.yml:ro
      grafana:
        image: grafana/grafana:11.1.4
        ports: ["3000:3000"]
""")
write("docker/observability/prometheus.yml", """
    global:
      scrape_interval: 15s
    scrape_configs:
      - job_name: insurance-services
        metrics_path: /actuator/prometheus
        static_configs:
          - targets:
              - host.docker.internal:8081
              - host.docker.internal:8082
              - host.docker.internal:8083
              - host.docker.internal:8084
              - host.docker.internal:8085
              - host.docker.internal:8087
              - host.docker.internal:8088
""")
write("docker/keycloak/insurance-realm.json", """
    {
      "realm": "insurance",
      "enabled": true,
      "roles": {
        "realm": [
          {"name": "ROLE_ADMIN"},
          {"name": "ROLE_EMPLOYER"},
          {"name": "ROLE_EMPLOYEE"}
        ]
      },
      "clients": [
        {
          "clientId": "insurance-platform",
          "enabled": true,
          "publicClient": true,
          "directAccessGrantsEnabled": true,
          "redirectUris": ["*"]
        }
      ],
      "users": [
        {
          "username": "admin",
          "enabled": true,
          "credentials": [{"type": "password", "value": "admin", "temporary": false}],
          "realmRoles": ["ROLE_ADMIN"]
        }
      ]
    }
""")

def k8s_for(name, port):
    return f"""
        apiVersion: apps/v1
        kind: Deployment
        metadata:
          name: {name}
          annotations:
            linkerd.io/inject: enabled
        spec:
          replicas: 2
          selector:
            matchLabels:
              app: {name}
          template:
            metadata:
              labels:
                app: {name}
              annotations:
                linkerd.io/inject: enabled
                prometheus.io/scrape: "true"
                prometheus.io/path: /actuator/prometheus
                prometheus.io/port: "{port}"
            spec:
              containers:
                - name: {name}
                  image: image-registry.openshift-image-registry.svc:5000/insurance/{name}:latest
                  ports:
                    - containerPort: {port}
                  envFrom:
                    - configMapRef:
                        name: insurance-common-config
                    - secretRef:
                        name: insurance-common-secret
                  readinessProbe:
                    httpGet:
                      path: /actuator/health/readiness
                      port: {port}
                  livenessProbe:
                    httpGet:
                      path: /actuator/health/liveness
                      port: {port}
        ---
        apiVersion: v1
        kind: Service
        metadata:
          name: {name}
        spec:
          selector:
            app: {name}
          ports:
            - port: {port}
              targetPort: {port}
        ---
        apiVersion: route.openshift.io/v1
        kind: Route
        metadata:
          name: {name}
        spec:
          to:
            kind: Service
            name: {name}
          port:
            targetPort: {port}
          tls:
            termination: edge
    """

write("kubernetes/base/configmap.yaml", """
    apiVersion: v1
    kind: ConfigMap
    metadata:
      name: insurance-common-config
    data:
      POSTGRES_HOST: postgres
      POSTGRES_DB: insurance
      KAFKA_BOOTSTRAP_SERVERS: kafka:9092
      KEYCLOAK_ISSUER_URI: http://keycloak:8080/realms/insurance
      OTEL_EXPORTER_OTLP_ENDPOINT: http://jaeger:4318/v1/traces
""")
write("kubernetes/base/secret.yaml", """
    apiVersion: v1
    kind: Secret
    metadata:
      name: insurance-common-secret
    type: Opaque
    stringData:
      POSTGRES_USER: insurance
      POSTGRES_PASSWORD: insurance
""")
for name, port in {
    "api-gateway": 8088,
    "employee-service": 8081,
    "employer-service": 8082,
    "contribution-service": 8083,
    "batch-service": 8084,
    "notification-service": 8085,
    "identity-service": 8086,
    "integration-service": 8087,
    "config-server": 8888,
}.items():
    write(f"kubernetes/services/{name}.yaml", k8s_for(name, port))

write("docs/architecture.md", """
    # Architecture

    ```text
    Clients
      |
      v
    API Gateway (Apigee-compatible route layout)
      |-- Employee Service -------- PostgreSQL
      |-- Employer Service -------- PostgreSQL
      |-- Contribution Service ---- PostgreSQL ---- Kafka topic: contribution.calculated
      |-- Batch Service ----------- Spring Batch --- Kafka topic: contribution.calculated
      |-- Identity Service -------- Keycloak Admin API boundary
      |-- Integration Service ----- Apache Camel REST -> Kafka
                                      |
                                      v
                              Notification Service
                                      |
                                      v
                              Structured logs -> OpenSearch

    Cross-cutting:
      Keycloak OIDC/JWT, Prometheus metrics, Jaeger tracing, Redis cache-ready config,
      Linkerd sidecar injection, Spring Cloud Config.
    ```
""")
write("docs/api-examples.md", """
    # API Examples

    ## Register Employer
    ```http
    POST /api/v1/employers
    Authorization: Bearer <admin-token>
    Content-Type: application/json

    {
      "registrationNumber": "7001234567",
      "legalName": "Riyadh Advanced Manufacturing Co",
      "sector": "Manufacturing"
    }
    ```

    ## Register Employee
    ```http
    POST /api/v1/employees
    Authorization: Bearer <admin-or-employer-token>
    Content-Type: application/json

    {
      "nationalId": "1999999999",
      "fullName": "Ahmed Ali Al-Saud",
      "employerId": "22222222-2222-2222-2222-222222222222",
      "monthlySalary": 12000.00
    }
    ```

    ## Calculate Contribution
    ```http
    POST /api/v1/contributions/calculate
    Authorization: Bearer <admin-or-employer-token>
    Content-Type: application/json

    {
      "employeeId": "11111111-1111-1111-1111-111111111111",
      "employerId": "22222222-2222-2222-2222-222222222222",
      "contributionMonth": "2026-04",
      "salary": 12000.00
    }
    ```

    Response contribution amounts use 10% employee plus 10% employer contribution.
""")
write("README.md", """
    # Enterprise Insurance Platform

    Production-oriented Java 21 / Spring Boot 3 microservices baseline for a Saudi Arabia insurance provider with GOSI-like employee, employer, contribution, monthly batch, notification, identity, and integration flows.

    ## Modules

    - `api-gateway`: Spring Cloud Gateway with Apigee-compatible route structure.
    - `identity-service`: Keycloak integration boundary for provisioning workflows.
    - `employee-service`: employee registration and lookup.
    - `employer-service`: employer registration and lookup.
    - `contribution-service`: 10% contribution calculation, history, Kafka publishing.
    - `batch-service`: Spring Batch monthly contribution event processing.
    - `notification-service`: Kafka consumer for contribution notifications.
    - `integration-service`: Apache Camel REST to Kafka route.
    - `common-lib`: API envelope, exceptions, event contracts, JWT support.
    - `config-server`: Spring Cloud Config server.

    ## Local Setup

    ```bash
    cd docker
    docker compose up -d
    cd ..
    mvn clean verify
    mvn -pl employee-service spring-boot:run
    ```

    Keycloak imports realm `insurance` with client `insurance-platform` and roles `ROLE_ADMIN`, `ROLE_EMPLOYER`, `ROLE_EMPLOYEE`.

    ## Observability

    - Prometheus: `http://localhost:9090`
    - Grafana: `http://localhost:3000`
    - Jaeger: `http://localhost:16686`
    - Service metrics: `/actuator/prometheus`
    - Swagger UI: `/swagger-ui.html`

    ## Kubernetes / OpenShift

    ```bash
    oc apply -f kubernetes/base
    oc apply -f kubernetes/services
    ```

    Deployment manifests include Linkerd injection annotations, readiness/liveness probes, ConfigMap, Secret, Services, and OpenShift Routes.

    ## Architecture

    See `docs/architecture.md` and `docs/api-examples.md`.
""")

print(f"Generated enterprise insurance platform at {ROOT}")
