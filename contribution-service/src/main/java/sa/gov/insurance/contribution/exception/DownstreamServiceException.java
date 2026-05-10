package sa.gov.insurance.contribution.exception;

import sa.gov.insurance.common.exception.BusinessException;

public class DownstreamServiceException extends BusinessException {
    public DownstreamServiceException(String serviceName, String message) {
        super("DOWNSTREAM_%s_ERROR".formatted(serviceName.toUpperCase().replace('-', '_')), message);
    }
}
