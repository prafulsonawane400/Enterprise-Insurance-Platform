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
    ApiResponse<List<ContributionResponse>> history(@PathVariable("employeeId") UUID employeeId) {
        return ApiResponse.ok("Contribution history", service.history(employeeId));
    }
}
