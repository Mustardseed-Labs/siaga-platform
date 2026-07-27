# /siaga-platform/siaga-platform/apps/api_gateway/README.md

# API Gateway

The API Gateway serves as the entry point for all client requests to the SIAGA platform. It is responsible for routing requests to the appropriate backend services, handling authentication, and aggregating responses.

## Features

- **Request Routing**: Directs incoming requests to the correct service based on the API endpoint.
- **Authentication**: Integrates with the authentication infrastructure to ensure secure access to services.
- **Response Aggregation**: Combines responses from multiple services into a single response for the client.
- **Rate Limiting**: Controls the number of requests a client can make to prevent abuse.

## Getting Started

To run the API Gateway locally, ensure you have Docker and Docker Compose installed. Then, follow these steps:

1. Clone the repository:
   ```
   git clone <repository-url>
   cd siaga-platform
   ```

2. Build and start the services:
   ```
   docker-compose up --build
   ```

3. Access the API Gateway at `http://localhost:8000`.

## Development

For development, you can use the following commands:

- **Run Tests**: Execute unit and integration tests.
- **Linting**: Use pre-commit hooks to ensure code quality.

Refer to the [Development Guide](../../Development%20Guide.md) for more details on contributing to the project.

## Documentation

For API documentation, visit the OpenAPI specification at `http://localhost:8000/docs`.

## License

This project is licensed under the MIT License. See the LICENSE file for details.