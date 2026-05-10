package sa.gov.insurance.contribution;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication(scanBasePackages = "sa.gov.insurance")
public class ContributionServiceApplication {
    public static void main(String[] args) {
        SpringApplication.run(ContributionServiceApplication.class, args);
    }
}
