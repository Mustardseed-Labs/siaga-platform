class NotFoundException(Exception):
    """Exception raised for not found errors."""
    pass


class UnauthorizedException(Exception):
    """Exception raised for unauthorized access errors."""
    pass


class BadRequestException(Exception):
    """Exception raised for bad request errors."""
    pass


class InternalServerErrorException(Exception):
    """Exception raised for internal server errors."""
    pass


class ConflictException(Exception):
    """Exception raised for conflict errors."""
    pass