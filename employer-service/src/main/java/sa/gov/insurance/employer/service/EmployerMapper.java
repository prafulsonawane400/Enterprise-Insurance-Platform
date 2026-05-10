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
