package sa.gov.insurance.contribution.config;

import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.kafka.support.serializer.JsonSerializer;
import org.springframework.boot.autoconfigure.kafka.DefaultKafkaProducerFactoryCustomizer;

@Configuration
public class KafkaProducerConfig {
    @Bean
    DefaultKafkaProducerFactoryCustomizer jsonProducerCustomizer() {
        return producerFactory -> producerFactory.updateConfigs(java.util.Map.of(JsonSerializer.ADD_TYPE_INFO_HEADERS, false));
    }
}
