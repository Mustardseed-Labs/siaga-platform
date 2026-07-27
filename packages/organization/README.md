# Organization Package

This package is part of the SIAGA platform, which serves as a Connected Care & Safety Operating System. The organization package is designed to encapsulate all functionalities related to organizational management within the platform.

## Structure

The organization package follows a modular structure, adhering to the principles of Domain Driven Design and Clean Architecture. It consists of the following components:

- **domain/**: Contains the domain models and business logic related to organizations.
- **application/**: Contains application services and use cases for managing organizations.
- **infrastructure/**: Contains infrastructure-related code, such as database access and external service integrations.
- **interfaces/**: Defines the interfaces for communication between different layers of the application.
- **tests/**: Contains unit and integration tests for the organization package.

## Usage

This package is intended to be reusable across different applications within the SIAGA platform. It should not contain any business logic specific to any particular domain, ensuring that it remains domain-neutral.

## Contribution

Contributions to this package should follow the guidelines outlined in the Development Guide. Please ensure that all code adheres to the project's coding standards and includes appropriate tests.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.