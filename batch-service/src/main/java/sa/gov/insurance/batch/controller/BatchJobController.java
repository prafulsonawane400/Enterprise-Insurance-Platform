package sa.gov.insurance.batch.controller;

import java.time.Instant;
import lombok.RequiredArgsConstructor;
import org.springframework.batch.core.Job;
import org.springframework.batch.core.JobParametersBuilder;
import org.springframework.batch.core.launch.JobLauncher;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.web.bind.annotation.*;
import sa.gov.insurance.common.api.ApiResponse;

@RestController @RequestMapping("/api/v1/batch") @RequiredArgsConstructor
public class BatchJobController {
    private final JobLauncher jobLauncher;
    private final Job monthlyContributionJob;

    @PostMapping("/monthly-contributions/run")
    @PreAuthorize("hasRole('ADMIN')")
    ApiResponse<String> run() throws Exception {
        var params = new JobParametersBuilder().addString("triggeredAt", Instant.now().toString()).toJobParameters();
        var execution = jobLauncher.run(monthlyContributionJob, params);
        return ApiResponse.ok("Batch job started", execution.getStatus().name());
    }
}
