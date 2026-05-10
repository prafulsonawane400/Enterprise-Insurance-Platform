package sa.gov.insurance.gateway.filter;

import java.util.UUID;
import org.slf4j.MDC;
import org.springframework.cloud.gateway.filter.GatewayFilterChain;
import org.springframework.cloud.gateway.filter.GlobalFilter;
import org.springframework.core.Ordered;
import org.springframework.http.HttpHeaders;
import org.springframework.http.server.reactive.ServerHttpRequest;
import org.springframework.http.server.reactive.ServerHttpRequestDecorator;
import org.springframework.stereotype.Component;
import org.springframework.web.server.ServerWebExchange;
import reactor.core.publisher.Mono;
import sa.gov.insurance.common.web.CorrelationIdConstants;

@Component
public class CorrelationIdGatewayFilter implements GlobalFilter, Ordered {

    @Override
    public Mono<Void> filter(ServerWebExchange exchange, GatewayFilterChain chain) {
        var incomingCorrelationId = exchange.getRequest().getHeaders().getFirst(CorrelationIdConstants.HEADER_NAME);
        var correlationId = incomingCorrelationId == null || incomingCorrelationId.isBlank()
                ? UUID.randomUUID().toString()
                : incomingCorrelationId;

        MDC.put(CorrelationIdConstants.MDC_KEY, correlationId);

        HttpHeaders writableHeaders = new HttpHeaders();
        writableHeaders.putAll(exchange.getRequest().getHeaders());
        writableHeaders.set(CorrelationIdConstants.HEADER_NAME, correlationId);

        ServerHttpRequest request = new ServerHttpRequestDecorator(exchange.getRequest()) {
            @Override
            public HttpHeaders getHeaders() {
                return writableHeaders;
            }
        };

        exchange.getResponse().getHeaders().set(CorrelationIdConstants.HEADER_NAME, correlationId);

        return chain.filter(exchange.mutate().request(request).build())
                .doFinally(signalType -> MDC.remove(CorrelationIdConstants.MDC_KEY));
    }

    @Override
    public int getOrder() {
        return Ordered.HIGHEST_PRECEDENCE;
    }
}
