package sa.gov.insurance.notification.config;

import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.security.config.annotation.web.builders.HttpSecurity;
import org.springframework.security.web.SecurityFilterChain;
import sa.gov.insurance.common.security.JwtSecurityConfigSupport;

@Configuration
public class SecurityConfig extends JwtSecurityConfigSupport {
    @Bean
    SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
        return resourceServer(http);
    }
}
