# Single agent workflow entry point

## Original request

“The consumer must use one workflow as well as the harness. It speed up the overall time.”

## Severity

Substantial

## Status

Superseded by the user's explicit clarification on 2026-12-17. “One workflow” refers to the CI entrypoint, not agent workflow documents. The earlier consolidation of resume generation and PR review was incorrect and was reverted by PR #38. The corrected CI-only task is [Task 11](../11-single-consumer-ci-entrypoint/README.md).

## Historical implementation

PR #38 merged resume generation and PR/release review into one agent workflow document. That change was reverted in PR #38. The existing consumer CI caller and Harness reusable workflow remain the intended CI architecture.

## Disposition

- Keep this record to preserve the original interpretation and existing commit ownership.
- Do not use this task as authority to consolidate agent workflows.
- Task 11 owns the clarified single-CI-entrypoint requirement.
