# ADR-0001: Monorepo

## Status

Accepted

## Context

The platform spans multiple capabilities and teams. A single repository reduces coordination overhead while keeping shared standards and tooling consistent.

## Decision

Use a monorepo structure for application, platform, and shared engineering assets.

## Alternatives

- Split repositories by domain.
- Use a polyrepo with duplicated tooling and standards.

## Consequences

The monorepo simplifies shared governance and cross-domain review, but requires clear ownership boundaries and disciplined change management.
