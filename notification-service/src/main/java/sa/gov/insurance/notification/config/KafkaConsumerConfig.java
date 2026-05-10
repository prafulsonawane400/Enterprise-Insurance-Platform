package sa.gov.insurance.notification.config;

import java.util.Map;
import org.apache.kafka.clients.consumer.ConsumerConfig;
import org.springframework.boot.autoconfigure.kafka.DefaultKafkaConsumerFactoryCustomizer;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.kafka.support.serializer.JsonDeserializer;
import sa.gov.insurance.common.event.ContributionCalculatedEvent;

@Configuration
public class KafkaConsumerConfig {
    @Bean
    DefaultKafkaConsumerFactoryCustomizer consumerCustomizer() {
        return consumerFactory -> consumerFactory.updateConfigs(Map.of(
                ConsumerConfig.VALUE_DESERIALIZER_CLASS_CONFIG, JsonDeserializer.class,
                JsonDeserializer.TRUSTED_PACKAGES, "sa.gov.insurance.common.event",
                JsonDeserializer.VALUE_DEFAULT_TYPE, ContributionCalculatedEvent.class.getName()));
    }
}
