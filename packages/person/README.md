# Person Package

The `person` package is part of the SIAGA platform, designed to encapsulate all functionalities related to person management within the Connected Care & Safety Operating System. This package follows the principles of Domain Driven Design and Clean Architecture, ensuring that it remains domain-neutral and reusable across various applications.

## Structure

The `person` package contains the following sub-packages:

- **domain/**: This sub-package will define the domain models related to person management.
- **application/**: This sub-package will contain application logic, including use cases and services.
- **infrastructure/**: This sub-package will handle the infrastructure concerns, such as database interactions and external service integrations.
- **interfaces/**: This sub-package will define the interfaces for communication between different layers of the application.
- **tests/**: This sub-package will include unit and integration tests to ensure the reliability and correctness of the package.

## Usage

This package is intended to be used as a building block for various applications within the SIAGA platform. It should not contain any business logic specific to healthcare, Hajj, or any other domain. Instead, it should provide a flexible and reusable set of functionalities that can be adapted to different contexts.

## Contribution

Contributions to the `person` package are welcome. Please adhere to the project's coding standards and guidelines outlined in the Development Guide.