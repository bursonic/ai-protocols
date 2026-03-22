# Python rule: Configuration

## Principle

**Externalize configuration** (environment, files, remote config services); **avoid hardcoding** environment-specific values, secrets, and endpoints in source.

## Practice

- Read settings from the project’s established mechanism (env vars, config files, secrets manager) consistently.
- Provide sensible defaults only for non-sensitive, non-environment-specific values; document required settings.
- Fail fast at startup or first use when required configuration is missing or invalid.

## Anti-patterns

- Secrets or production URLs committed in code.
- Silent fallback to unsafe defaults when configuration is missing.
