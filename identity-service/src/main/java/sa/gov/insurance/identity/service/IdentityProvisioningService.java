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
