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
    ApiResponse<EmployeeResponse> find(@PathVariable("id") UUID id) {
        return ApiResponse.ok("Employee found", service.find(id));
    }

    @GetMapping
    @PreAuthorize("hasAnyRole('ADMIN','EMPLOYER')")
    ApiResponse<List<EmployeeResponse>> list() {
        return ApiResponse.ok("Employees listed", service.list());
    }
}
