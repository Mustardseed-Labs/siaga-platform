# /siaga-platform/siaga-platform/packages/shared/README.md

# Shared Package

This package contains shared components and utilities that can be reused across different domain packages within the SIAGA platform. 

## Structure

The shared package follows a modular structure, which includes:

- **domain/**: Contains domain models and business logic that can be utilized by other packages.
- **application/**: Holds application services and use cases that orchestrate the interaction between the domain and infrastructure layers.
- **infrastructure/**: Includes implementations for external services, data access, and other infrastructure-related concerns.
- **interfaces/**: Defines interfaces for communication between different components and packages.
- **tests/**: Contains unit and integration tests for the shared components.

## Usage

Components in this package should be designed to be reusable and domain-neutral, adhering to the principles of the SIAGA platform. 

## Contribution

Contributions to the shared package should focus on enhancing reusability and maintaining the domain-neutrality of the components. Please follow the guidelines outlined in the Development Guide for contributing to this package.