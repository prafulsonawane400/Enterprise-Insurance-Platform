package sa.gov.insurance.integration.route;

import org.apache.camel.builder.RouteBuilder;
import org.springframework.stereotype.Component;

@Component
public class ExternalContributionRoute extends RouteBuilder {
    @Override
    public void configure() {
        from("platform-http:/external/contributions?httpMethodRestrict=POST")
                .routeId("external-contribution-rest-to-kafka")
                .log("external_contribution_payload_received ${body}")
                .setHeader("kafka.KEY", simple("${date:now:yyyyMMddHHmmssSSS}"))
                .to("kafka:external.contribution.received?brokers={{spring.kafka.bootstrap-servers}}");
    }
}
