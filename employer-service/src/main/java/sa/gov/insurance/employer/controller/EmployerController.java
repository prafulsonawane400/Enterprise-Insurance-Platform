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
    ApiResponse<EmployerResponse> find(@PathVariable("id") UUID id) {
        return ApiResponse.ok("Employer found", service.find(id));
    }

    @GetMapping @PreAuthorize("hasRole('ADMIN')")
    ApiResponse<List<EmployerResponse>> list() {
        return ApiResponse.ok("Employers listed", service.list());
    }
}
