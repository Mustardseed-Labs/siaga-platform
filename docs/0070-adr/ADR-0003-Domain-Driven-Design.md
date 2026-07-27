# ADR-0003: Domain-Driven Design

## Status

Accepted

## Context

The platform serves multiple connected care domains, each with distinct language and workflows.

## Decision

Organize the codebase around domain-driven modules and bounded contexts.

## Alternatives

- Feature-driven structure with weak domain boundaries.
- Shared everything architecture with high coupling.

## Consequences

The domain model becomes easier to reason about and evolve, but domain teams must maintain shared terminology and integration contracts.
