# ADR-0002: Hexagonal Architecture

## Status

Accepted

## Context

The platform must evolve without tightly coupling domain logic to infrastructure concerns.

## Decision

Adopt hexagonal architecture so domain logic is isolated behind ports and adapters.

## Alternatives

- Layered architecture with broad coupling.
- Anemic domain models embedded directly in infrastructure code.

## Consequences

This improves testability and portability, while requiring consistent boundary definitions and adapter implementations.
