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
