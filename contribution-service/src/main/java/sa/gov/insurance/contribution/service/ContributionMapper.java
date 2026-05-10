package sa.gov.insurance.contribution.service;

import org.mapstruct.Mapper;
import org.mapstruct.Mapping;
import sa.gov.insurance.contribution.dto.ContributionResponse;
import sa.gov.insurance.contribution.entity.Contribution;

@Mapper(componentModel = "spring")
public interface ContributionMapper {
    @Mapping(target = "contributionMonth", expression = "java(contribution.month())")
    ContributionResponse toResponse(Contribution contribution);
}
