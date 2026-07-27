# /siaga-platform/siaga-platform/tests/README.md

# SIAGA Platform Tests

This directory contains the test suite for the SIAGA platform. It is organized into unit and integration tests to ensure the reliability and correctness of the platform's components.

## Directory Structure

- **unit/**: Contains unit tests for individual components and functions. These tests focus on testing small parts of the code in isolation.
  
- **integration/**: Contains integration tests that verify the interactions between different components of the system. These tests ensure that the components work together as expected.

## Running Tests

To run the tests, use the following command:

```bash
pytest
```

Make sure to have all dependencies installed and the environment configured properly.

## Writing Tests

When adding new tests, please follow these guidelines:

- Organize tests in the appropriate directory (unit or integration).
- Use descriptive names for test functions to indicate what they are testing.
- Ensure that tests are isolated and do not depend on each other.
- Write tests for both positive and negative scenarios.

## Code Quality

Ensure that your tests adhere to the project's code quality standards. Use tools like Black and Ruff to format and lint your code before committing.

## Contribution

If you would like to contribute to the test suite, please follow the guidelines outlined in the [Development Guide](../Development%20Guide.md).