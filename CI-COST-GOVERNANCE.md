# CI/CD cost governance v1 — proposed standard

## Objective and authority
Target zero additional paid Actions expenditure without weakening security, required checks, branch protection, deployment verification or independent acceptance. Billing settings and visibility changes require separate owner authorization. Never expose private inventory, usage, secrets or billing exports in public repositories.

## Admission policy
Obtain authoritative current billing-period usage, budget and runner pricing before any potentially billable mutation, including merges and their post-merge checks. Unknown/stale usage or pricing means hold potentially billable mutations; read-only review continues. Verified free standard public hosted runners are exempt from the billable admission thresholds. No larger/paid runner or paid external service without separate authorization. Never infer a reset from the calendar. Thresholds: <60% normal; 60–80% batch/cache; 80–90% essential CI; 90–95% critical fixes and required acceptance only with verified headroom; >=95% hold potentially billable mutations. Account for queued jobs, concurrent actors and post-merge work; the billing budget is the hard backstop, not these estimates.

## Workflow changes
Inventory triggers, runner labels, job durations, required check names, permissions, dependencies and deployment semantics before editing. Prefer PR validation plus main-only push validation when equivalent; retain merge queue and protected branch triggers where needed. Cancel superseded PR validation only, scoped to workflow and PR ref; never cancel necessary deployment or main validation. Cache lockfile-keyed dependencies without secrets or unsafe trust crossover. Set evidence-based timeouts; retain necessary security and compatibility tests. Avoid path filters on required workflows unless a stable required gate always reports the correct result. Preserve exact-head and post-merge evidence; no skip-ci bypass. Pin trusted actions per existing policy. Batch validated changes; no speculative reruns, retry only failed jobs after diagnosis. Apply changes through focused PRs with expected-head review; do not interfere with active implementation branches.

## Audit and reporting
Use authorized billing usage exports as source of truth; distinguish included usage, billed usage and estimated runner minutes. Inventory all repositories including support repositories, paginate and record timestamp. Per repository record visibility, runner class, workflow path, event, run/job IDs, head SHA, attempt, duration, conclusion, estimated billable minutes, duplication candidate and required check dependencies. Do not infer charges from elapsed workflow time. Record missing evidence explicitly. Compare like-for-like 7/30-day usage, successful acceptance count, cost per accepted change, duplicate/superseded runs and failure/retry rate. Keep private metrics outside public repositories. Do not introduce scheduled Actions just to measure Actions usage.

## Rollout and acceptance
1. Owner verifies hard-stop zero additional spending budget and current billing export.
2. Inventory workflows and baseline usage; prioritize highest verified consumers.
3. Pilot one independent private repository only when admission allows, compare before/after triggers and verify exact-head required checks plus post-merge checks.
4. Roll out in bounded batches, respecting active PR ownership; revert any change that loses coverage.
5. Separately assess public-release candidates: history/secret scan, licensing, confidential data, dependency and protection implications, explicit owner approval. Never publish automatically.
6. Publish private read-only dashboard from billing exports and run/job evidence, no new paid compute.
7. Accept only with measured savings, unchanged required gates and verified billing cap. If evidence unavailable, status remains pending.
