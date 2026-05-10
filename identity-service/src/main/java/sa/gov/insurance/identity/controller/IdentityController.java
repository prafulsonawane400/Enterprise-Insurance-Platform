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
