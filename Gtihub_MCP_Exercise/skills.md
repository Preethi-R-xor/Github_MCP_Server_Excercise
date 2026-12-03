# Bug Fix and Pull Request Workflow

Use this workflow when asked to investigate or fix bugs in this repository.

## Workflow

1. Inspect the repository guidance, relevant code, and current Git status before editing. Preserve unrelated work and follow existing project conventions.
2. Identify the reported bug and reproduce it with a focused test or the smallest reliable check. If the request is ambiguous, ask for clarification rather than guessing at behavior.
3. Make the smallest change that fixes the root cause. Add or update focused tests for the behavior being fixed.
4. Run the relevant tests and checks. Review the final diff for unrelated changes, accidental secrets, and correctness.
5. If the fix is verified and the user requested this workflow, create a descriptive feature branch from the repository's default branch. Never commit directly to the default branch.
6. Commit only the relevant changes with a concise, descriptive message. Push the feature branch and create a pull request against the default branch.
7. Give the pull request a clear title and description summarizing the bug, fix, and tests run. Include the PR link in the final response.

## Stop conditions

- Do not commit or open a PR when no relevant change was made.
- If a focused test fails, the cause is unclear, or verification cannot be completed, report the issue and ask how to proceed instead of presenting the change as verified.
- Do not force-push, bypass repository checks, alter unrelated changes, or include credentials, tokens, or other secrets.
- Do not merge the pull request unless the user separately asks.
