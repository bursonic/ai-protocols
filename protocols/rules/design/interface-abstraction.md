# Design rule: Interface abstraction

## Principle

Inner layers **depend on abstractions** (interfaces, protocols, ports)—**not** on concrete implementations. Callers remain stable when implementations change.

## Practice

- Define narrow contracts for what the domain or application needs from outside (load, save, notify, clock, id generation).
- Implement those contracts in infrastructure; swap or mock them in tests.

## Anti-patterns

- Constructing concrete SDK clients inside domain code.
- “Interfaces” that mirror a single vendor’s API one-to-one, forcing domain to speak the vendor’s language.
