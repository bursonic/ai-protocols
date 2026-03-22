# Python rule: Security

## Principle

**Validate and sanitize untrusted input** at trust boundaries; **avoid unsafe primitives** (`eval`, `exec`, arbitrary deserialization of untrusted data) unless rigorously justified and isolated.

## Practice

- Use parameterized queries or bound APIs for data stores; never build SQL or shell commands by string concatenation with raw user input.
- Treat paths, URLs, and serialized payloads as untrusted until validated.
- Follow the principle of least privilege for credentials and file access.

## Anti-patterns

- Trusting client-supplied identifiers without authorization checks.
- Logging or exposing stack traces with secrets in production-facing output.
