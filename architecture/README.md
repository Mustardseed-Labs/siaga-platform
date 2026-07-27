# Architecture Overview

The architecture of the SIAGA platform is designed to support a long-lived, reusable Connected Care & Safety Operating System. This document outlines the key architectural principles and decisions that guide the development of the platform.

## Architectural Principles

1. **Hexagonal Architecture**: The system is structured to separate the core business logic from external concerns such as user interfaces, databases, and third-party services. This allows for easier testing and maintenance.

2. **Domain Driven Design (DDD)**: The architecture is centered around the domain model, ensuring that the business logic is encapsulated within domain packages. Each domain package represents a specific business capability and is designed to be independent and reusable.

3. **Clean Architecture**: The system is organized in layers, with clear boundaries between the domain, application, infrastructure, and interface layers. This promotes separation of concerns and enhances the maintainability of the codebase.

## Project Structure

The project is organized into several key directories:

- **backend/**: Contains the backend application code, including the FastAPI application, database models, authentication logic, and API routes.
- **apps/**: Houses different applications that utilize the SIAGA platform, such as the API Gateway and Command Center.
- **packages/**: Contains domain packages for various capabilities, each with its own domain, application, infrastructure, interfaces, and tests directories.
- **tests/**: Includes unit and integration tests for the entire project.
- **docs/**: Contains documentation related to the project, including guides and architectural decisions.

## Key Technologies

- **FastAPI**: A modern web framework for building APIs with Python 3.13, known for its performance and ease of use.
- **SQLAlchemy**: An ORM for database interactions, providing a high-level abstraction over SQL.
- **Alembic**: A lightweight database migration tool for use with SQLAlchemy.
- **PostgreSQL**: The chosen relational database for storing application data.
- **Redis**: Used for caching and managing stateful data.
- **Docker**: For containerization, ensuring consistent environments across development, testing, and production.

## Conclusion

The architecture of the SIAGA platform is designed to be flexible, maintainable, and scalable. By adhering to these principles and utilizing modern technologies, the platform aims to provide a robust foundation for various industry solutions while remaining domain-neutral.