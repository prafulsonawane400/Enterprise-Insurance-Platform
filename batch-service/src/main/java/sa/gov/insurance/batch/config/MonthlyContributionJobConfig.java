package sa.gov.insurance.batch.config;

import java.math.BigDecimal;
import java.time.YearMonth;
import java.util.UUID;
import lombok.extern.slf4j.Slf4j;
import org.springframework.batch.core.Job;
import org.springframework.batch.core.Step;
import org.springframework.batch.core.job.builder.JobBuilder;
import org.springframework.batch.core.repository.JobRepository;
import org.springframework.batch.core.step.builder.StepBuilder;
import org.springframework.batch.item.ItemProcessor;
import org.springframework.batch.item.ItemWriter;
import org.springframework.batch.item.support.ListItemReader;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.transaction.PlatformTransactionManager;
import sa.gov.insurance.batch.dto.EmployeeSalaryRecord;
import sa.gov.insurance.common.event.ContributionCalculatedEvent;

@Slf4j @Configuration
public class MonthlyContributionJobConfig {
    @Bean
    Job monthlyContributionJob(JobRepository jobRepository, Step monthlyContributionStep) {
        return new JobBuilder("monthlyContributionJob", jobRepository).start(monthlyContributionStep).build();
    }

    @Bean
    Step monthlyContributionStep(JobRepository jobRepository, PlatformTransactionManager transactionManager,
                                 ItemProcessor<EmployeeSalaryRecord, ContributionCalculatedEvent> processor,
                                 ItemWriter<ContributionCalculatedEvent> writer) {
        return new StepBuilder("monthlyContributionStep", jobRepository)
                .<EmployeeSalaryRecord, ContributionCalculatedEvent>chunk(100, transactionManager)
                .reader(new ListItemReader<>(EmployeeSalaryRecord.sample()))
                .processor(processor)
                .writer(writer)
                .build();
    }

    @Bean
    ItemProcessor<EmployeeSalaryRecord, ContributionCalculatedEvent> contributionProcessor() {
        return record -> {
            var amount = record.salary().multiply(new BigDecimal("0.10"));
            return new ContributionCalculatedEvent(UUID.randomUUID(), record.employeeId(), record.employerId(), YearMonth.now().minusMonths(1), record.salary(), amount, amount, amount.add(amount), java.time.Instant.now());
        };
    }

    @Bean
    ItemWriter<ContributionCalculatedEvent> contributionWriter(KafkaTemplate<String, ContributionCalculatedEvent> kafkaTemplate) {
        return chunk -> {
            for (var event : chunk) {
                kafkaTemplate.send("contribution.calculated", event.employeeId().toString(), event);
                log.info("monthly_batch_contribution_published employeeId={} month={}", event.employeeId(), event.contributionMonth());
            }
        };
    }
}
