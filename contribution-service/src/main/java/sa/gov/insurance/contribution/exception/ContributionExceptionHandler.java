package sa.gov.insurance.contribution.exception;

import jakarta.servlet.http.HttpServletRequest;
import java.time.Instant;
import java.util.List;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;
import sa.gov.insurance.common.exception.BusinessException;
import sa.gov.insurance.common.exception.ErrorResponse;

@RestControllerAdvice
public class ContributionExceptionHandler {

    @ExceptionHandler(EmployeeNotFoundException.class)
    ResponseEntity<ErrorResponse> handleEmployeeNotFound(EmployeeNotFoundException ex, HttpServletRequest request) {
        return ResponseEntity.status(HttpStatus.NOT_FOUND)
                .body(new ErrorResponse(ex.code(), ex.getMessage(), request.getRequestURI(), Instant.now(), List.of()));
    }

    @ExceptionHandler(EmployerNotFoundException.class)
    ResponseEntity<ErrorResponse> handleEmployerNotFound(EmployerNotFoundException ex, HttpServletRequest request) {
        return ResponseEntity.status(HttpStatus.NOT_FOUND)
                .body(new ErrorResponse(ex.code(), ex.getMessage(), request.getRequestURI(), Instant.now(), List.of()));
    }

    @ExceptionHandler(EmployeeEmployerMismatchException.class)
    ResponseEntity<ErrorResponse> handleEmployeeEmployerMismatch(EmployeeEmployerMismatchException ex, HttpServletRequest request) {
        return ResponseEntity.status(HttpStatus.UNPROCESSABLE_ENTITY)
                .body(new ErrorResponse(ex.code(), ex.getMessage(), request.getRequestURI(), Instant.now(), List.of()));
    }

    @ExceptionHandler(DownstreamServiceException.class)
    ResponseEntity<ErrorResponse> handleDownstream(DownstreamServiceException ex, HttpServletRequest request) {
        return ResponseEntity.status(HttpStatus.SERVICE_UNAVAILABLE)
                .body(new ErrorResponse(ex.code(), ex.getMessage(), request.getRequestURI(), Instant.now(), List.of()));
    }

    @ExceptionHandler(BusinessException.class)
    ResponseEntity<ErrorResponse> handleBusiness(BusinessException ex, HttpServletRequest request) {
        return ResponseEntity.status(HttpStatus.UNPROCESSABLE_ENTITY)
                .body(new ErrorResponse(ex.code(), ex.getMessage(), request.getRequestURI(), Instant.now(), List.of()));
    }
}
