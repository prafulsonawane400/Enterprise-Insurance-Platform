package sa.gov.insurance.common.exception;

import java.time.Instant;
import java.util.List;

public record ErrorResponse(String code, String message, String path, Instant timestamp, List<String> details) {
}
