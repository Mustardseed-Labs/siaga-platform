# SIAGA Platform Backend

This directory contains the backend application code for the SIAGA Connected Care & Safety Operating System. The backend is built using FastAPI and follows best practices in software architecture, including Hexagonal Architecture, Domain Driven Design, and Clean Architecture.

## Structure

The backend is organized into several key components:

- **app/**: Contains the main application code, including API routes, core functionality, database models, and authentication.
- **alembic/**: Contains migration scripts and configuration for managing database schema changes.
- **tests/**: Contains unit and integration tests to ensure the reliability and correctness of the application.

## Getting Started

To get started with the backend development, follow these steps:

1. **Clone the Repository**: Clone the SIAGA platform repository to your local machine.
2. **Set Up Environment**: Create a `.env` file based on the `.env.example` template and configure your environment variables.
3. **Install Dependencies**: Use `pip` to install the required Python packages listed in `pyproject.toml`.
4. **Run Migrations**: Use Alembic to apply database migrations.
5. **Start the Application**: Use Docker or run the FastAPI application directly to start the backend server.

## Development Guidelines

- Follow the coding standards and practices outlined in the [Development Guide](../Development%20Guide.md).
- Ensure that all new features and changes are covered by tests.
- Use pre-commit hooks to maintain code quality.

## Documentation

Refer to the following documents for more detailed information:

- [Architecture](../Architecture.md): Overview of the architectural decisions and design principles.
- [Getting Started](../Getting%20Started.md): Step-by-step guide to setting up the project.
- [Testing](../tests/README.md): Information on how to run tests and write new ones.

## Contributing

Contributions are welcome! Please refer to the [Development Guide](../Development%20Guide.md) for guidelines on how to contribute to the project.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.