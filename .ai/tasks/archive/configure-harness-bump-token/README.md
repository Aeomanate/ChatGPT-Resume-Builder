# Configure Harness bump automation token

## Original request

Defer the optional token configuration and keep it as a backlog task.

## Severity

Additive

## Context and constraints

- The consumer-owned Harness bump workflow already falls back to GITHUB_TOKEN.
- Without HARNESS_BUMP_TOKEN, GitHub may require approval before workflows run on a bot-created pull request.
- Scope the fine-grained token to Aeomanate/ChatGPT-Resume-Builder only.

## Acceptance criteria

- Create a fine-grained token with Contents and Pull requests read/write permissions.
- Store it as the repository Actions secret HARNESS_BUMP_TOKEN.
- Verify a naturally triggered scheduled or main-push bump PR starts the normal consumer CI without manual approval.
- Do not trigger workflows manually.

## Subtasks

- [ ] Create a repository-scoped fine-grained token.
- [ ] Configure the HARNESS_BUMP_TOKEN Actions secret.
- [ ] Verify automatic CI on the next naturally triggered bump PR.

## Pull-request allocation

- Follow-up configuration task for the consumer repository; no implementation PR is required unless the workflow contract changes.

## Disposition

**Superseded.** PR #33 replaces standalone Harness bump automation with a same-PR pin-freshness gate. The consumer updates the Harness gitlink on the PR being validated; no separate bump workflow, branch, PR or Actions token is required. No token or secret was created.
