# Development Guide for SIAGA Platform

## Introduction
This document serves as a guide for developers contributing to the SIAGA platform. It outlines best practices, coding standards, and the development workflow to ensure consistency and quality across the project.

## Getting Started
1. **Clone the Repository**
   ```bash
   git clone https://github.com/your-username/siaga-platform.git
   cd siaga-platform
   ```

2. **Set Up Environment**
   - Copy the `.env.example` to `.env` and configure your environment variables.
   - Ensure you have Python 3.13 installed.
   - Create a virtual environment and activate it:
     ```bash
     python -m venv venv
     source venv/bin/activate  # On Windows use `venv\Scripts\activate`
     ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Coding Standards
- Follow PEP 8 guidelines for Python code.
- Use type hints for function signatures.
- Write meaningful comments and docstrings for all public functions and classes.
- Use `Black` for code formatting and `Ruff` for linting.

## Development Workflow
1. **Branching**
   - Create a new branch for your feature or bug fix:
     ```bash
     git checkout -b feature/your-feature-name
     ```

2. **Testing**
   - Write unit tests for new features and ensure existing tests pass.
   - Run tests using:
     ```bash
     pytest
     ```

3. **Pre-commit Hooks**
   - Ensure your code passes all pre-commit hooks before committing:
     ```bash
     pre-commit run --all-files
     ```

4. **Commit Changes**
   - Commit your changes with a descriptive message:
     ```bash
     git commit -m "Add feature: your feature description"
     ```

5. **Push Changes**
   - Push your branch to the remote repository:
     ```bash
     git push origin feature/your-feature-name
     ```

6. **Create a Pull Request**
   - Open a pull request on GitHub for review.

## Documentation
- Update relevant documentation in the `docs` directory as needed.
- Ensure that any new features are documented in the `README.md` or other appropriate files.

## Conclusion
Following this guide will help maintain the quality and consistency of the SIAGA platform. Thank you for your contributions!