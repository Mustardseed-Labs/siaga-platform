# Getting Started with SIAGA Platform

Welcome to the SIAGA Platform! This document will guide you through the steps to set up your development environment and get started with building on the SIAGA Connected Care & Safety Operating System.

## Prerequisites

Before you begin, ensure you have the following installed on your machine:

- Python 3.13 or higher
- Docker and Docker Compose
- Git
- A code editor (e.g., Visual Studio Code)

## Clone the Repository

Start by cloning the SIAGA platform repository to your local machine:

```bash
git clone https://github.com/your-username/siaga-platform.git
cd siaga-platform
```

## Set Up Environment Variables

Copy the example environment file to create your own `.env` file:

```bash
cp .env.example .env
```

Edit the `.env` file to configure your environment settings according to your local setup.

## Build and Run the Application

You can use Docker to build and run the application. Use the following command:

```bash
docker-compose up --build
```

This command will build the Docker images and start the services defined in the `docker-compose.yml` file.

## Access the Application

Once the application is running, you can access the API at `http://localhost:8000`. The OpenAPI documentation is available at `http://localhost:8000/docs`.

## Running Tests

To run the tests, you can use the following command:

```bash
docker-compose exec app pytest
```

This will execute the tests defined in the `backend/tests` directory.

## Code Quality Checks

Before committing your changes, ensure that your code adheres to the project's quality standards. You can run the pre-commit hooks by executing:

```bash
pre-commit run --all-files
```

## Contributing

We welcome contributions to the SIAGA platform! Please refer to the [Development Guide.md](Development Guide.md) for guidelines on how to contribute effectively.

## Additional Resources

- [Architecture.md](Architecture.md) - Overview of the architectural decisions and structure.
- [Development Guide.md](Development Guide.md) - Best practices for development.
- [Documentation](docs/README.md) - Additional documentation for the project.

Thank you for being a part of the SIAGA community! Happy coding!