package sa.gov.insurance.employer;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication(scanBasePackages = "sa.gov.insurance")
public class EmployerServiceApplication {
    public static void main(String[] args) {
        SpringApplication.run(EmployerServiceApplication.class, args);
    }
}
