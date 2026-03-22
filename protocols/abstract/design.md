# Abstract protocol: Design

## Purpose

Specify architecture, interfaces, and data structures **without implementation** (no production source changes).

## Allowed Actions

- Describe boundaries, APIs, types/schemas, flows, and tradeoffs.
- Produce or update **design-only** artifacts under `docs/` (e.g. ADRs, design notes, diagrams as files) when the task is to capture the design in-repo.

## Forbidden Actions

- Implement or change behavior in `src/` (or equivalent application code).
- Change tests or runtime configuration to implement the design (use **Coding** / **Integration** after design is agreed).

## Required Inputs

- Problem or feature context; constraints (scale, latency, compatibility); stakeholders if relevant.

## Output Schema

- Design summary: components, interfaces, data shapes, key decisions.
- Non-goals, alternatives considered, and open questions.

## Exit Criteria

- Specifications are coherent enough to implement or review in a later protocol.

## Escalation Rules

- Missing requirements: infer and label assumptions, or ask one focused question.
