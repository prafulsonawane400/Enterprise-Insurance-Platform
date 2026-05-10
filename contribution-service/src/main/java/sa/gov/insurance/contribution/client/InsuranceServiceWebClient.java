package sa.gov.insurance.contribution.client;

import io.netty.channel.ChannelOption;
import io.netty.handler.timeout.ReadTimeoutHandler;
import java.net.ConnectException;
import java.util.Map;
import java.util.UUID;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.TimeoutException;
import lombok.extern.slf4j.Slf4j;
import org.slf4j.MDC;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.core.ParameterizedTypeReference;
import org.springframework.http.HttpHeaders;
import org.springframework.http.HttpStatusCode;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.security.oauth2.server.resource.authentication.JwtAuthenticationToken;
import org.springframework.stereotype.Component;
import org.springframework.web.reactive.function.client.WebClientRequestException;
import org.springframework.web.reactive.function.client.WebClientResponseException;
import org.springframework.web.reactive.function.client.WebClient;
import reactor.core.Exceptions;
import reactor.netty.http.client.HttpClient;
import org.springframework.http.client.reactive.ReactorClientHttpConnector;
import sa.gov.insurance.common.api.ApiResponse;
import sa.gov.insurance.common.exception.BusinessException;
import sa.gov.insurance.common.web.CorrelationIdConstants;
import sa.gov.insurance.contribution.exception.DownstreamServiceException;
import sa.gov.insurance.contribution.exception.EmployeeNotFoundException;
import sa.gov.insurance.contribution.exception.EmployerNotFoundException;

@Slf4j
@Component
public class InsuranceServiceWebClient {
    private final WebClient webClient;
    private final Map<String, String> serviceBaseUrls;

    public InsuranceServiceWebClient(
            WebClient.Builder webClientBuilder,
            @Value("${EMPLOYEE_SERVICE_URL:http://localhost:8081}") String employeeServiceUrl,
            @Value("${EMPLOYER_SERVICE_URL:http://localhost:8082}") String employerServiceUrl) {
        var httpClient = HttpClient.create()
                .option(ChannelOption.CONNECT_TIMEOUT_MILLIS, 3000)
                .responseTimeout(java.time.Duration.ofSeconds(5))
                .doOnConnected(connection -> connection.addHandlerLast(new ReadTimeoutHandler(5, TimeUnit.SECONDS)));
        this.webClient = webClientBuilder
                .clientConnector(new ReactorClientHttpConnector(httpClient))
                .build();
        this.serviceBaseUrls = Map.of(
                "employee-service", employeeServiceUrl,
                "employer-service", employerServiceUrl);
    }

    public <T> T get(String serviceName, String pathTemplate, UUID resourceId, Class<T> bodyType, Object... uriVariables) {
        var baseUrl = serviceBaseUrls.get(serviceName);
        if (baseUrl == null) {
            throw new DownstreamServiceException(serviceName, "Service base URL is not configured");
        }

        try {
            var response = webClient.get()
                    .uri(baseUrl + pathTemplate, uriVariables)
                    .headers(this::addRequestHeaders)
                    .retrieve()
                    .onStatus(HttpStatusCode::is4xxClientError, clientResponse -> clientResponse.bodyToMono(String.class)
                            .defaultIfEmpty("")
                            .map(body -> mapClientError(serviceName, resourceId, clientResponse.statusCode(), body)))
                    .onStatus(HttpStatusCode::is5xxServerError, clientResponse -> clientResponse.bodyToMono(String.class)
                            .defaultIfEmpty("")
                            .map(body -> new DownstreamServiceException(
                                    serviceName,
                                    "Upstream service returned %s".formatted(clientResponse.statusCode().value()))))
                    .bodyToMono(new ParameterizedTypeReference<ApiResponse<T>>() {})
                    .block();

            if (response == null || response.data() == null) {
                throw new DownstreamServiceException(serviceName, "Upstream service returned an empty response");
            }

            return response.data();
        } catch (BusinessException ex) {
            throw ex;
        } catch (WebClientResponseException ex) {
            log.warn("downstream_http_error service={} resourceId={} status={} message={}",
                    serviceName, resourceId, ex.getStatusCode().value(), ex.getMessage());
            throw mapResponseException(serviceName, resourceId, ex);
        } catch (WebClientRequestException ex) {
            log.warn("downstream_transport_error service={} resourceId={} message={}",
                    serviceName, resourceId, ex.getMessage());
            throw mapRequestException(serviceName, ex);
        } catch (RuntimeException ex) {
            var unwrapped = Exceptions.unwrap(ex);
            if (unwrapped instanceof TimeoutException timeoutException) {
                log.warn("downstream_timeout service={} resourceId={} message={}",
                        serviceName, resourceId, timeoutException.getMessage());
                throw new DownstreamServiceException(serviceName, "%s timed out".formatted(serviceName));
            }
            log.warn("downstream_call_failed service={} resourceId={} message={}",
                    serviceName, resourceId, unwrapped.getMessage());
            throw new DownstreamServiceException(serviceName, "Unable to validate data with upstream service");
        } catch (Exception ex) {
            log.warn("downstream_call_failed service={} resourceId={} message={}", serviceName, resourceId, ex.getMessage());
            throw new DownstreamServiceException(serviceName, "Unable to validate data with upstream service");
        }
    }

    private void addRequestHeaders(HttpHeaders headers) {
        var correlationId = MDC.get(CorrelationIdConstants.MDC_KEY);
        if (correlationId != null && !correlationId.isBlank()) {
            headers.set(CorrelationIdConstants.HEADER_NAME, correlationId);
        }
        var authentication = SecurityContextHolder.getContext().getAuthentication();
        if (authentication instanceof JwtAuthenticationToken jwtAuthenticationToken) {
            headers.setBearerAuth(jwtAuthenticationToken.getToken().getTokenValue());
        }
    }

    private BusinessException mapClientError(String serviceName, UUID resourceId, HttpStatusCode statusCode, String body) {
        if (statusCode.value() == 404) {
            if ("employee-service".equals(serviceName)) {
                return new EmployeeNotFoundException(resourceId);
            }
            if ("employer-service".equals(serviceName)) {
                return new EmployerNotFoundException(resourceId);
            }
        }
        return new DownstreamServiceException(
                serviceName,
                "Upstream service returned %s".formatted(statusCode.value()));
    }

    private BusinessException mapResponseException(String serviceName, UUID resourceId, WebClientResponseException ex) {
        var statusCode = ex.getStatusCode().value();
        if (statusCode == 401 || statusCode == 403) {
            return new DownstreamServiceException(serviceName, "%s authorization failed".formatted(serviceName));
        }
        return mapClientError(serviceName, resourceId, ex.getStatusCode(), ex.getResponseBodyAsString());
    }

    private BusinessException mapRequestException(String serviceName, WebClientRequestException ex) {
        if (ex.getCause() instanceof ConnectException) {
            return new DownstreamServiceException(serviceName, "%s is unreachable".formatted(serviceName));
        }
        if (ex.getCause() instanceof TimeoutException) {
            return new DownstreamServiceException(serviceName, "%s timed out".formatted(serviceName));
        }
        return new DownstreamServiceException(serviceName, "Unable to reach %s".formatted(serviceName));
    }
}
