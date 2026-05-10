package sa.gov.insurance.notification.service;

import lombok.extern.slf4j.Slf4j;
import org.springframework.kafka.annotation.KafkaListener;
import org.springframework.stereotype.Service;
import sa.gov.insurance.common.event.ContributionCalculatedEvent;

@Slf4j @Service
public class ContributionNotificationListener {
    @KafkaListener(topics = "contribution.calculated", groupId = "notification-service")
    public void onContributionCalculated(ContributionCalculatedEvent event) {
        log.info("notification_event_received employeeId={} employerId={} month={} total={}",
                event.employeeId(), event.employerId(), event.contributionMonth(), event.totalContribution());
    }
}
