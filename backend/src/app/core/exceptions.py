"""Custom exception classes"""

class APIException(Exception):
    """Base API exception"""
    def __init__(self, detail: str, status_code: int = 400, error_code: str = "ERROR"):
        self.detail = detail
        self.status_code = status_code
        self.error_code = error_code

class AuthenticationException(APIException):
    """Authentication error"""
    def __init__(self, detail: str = "Authentication failed"):
        super().__init__(detail, status_code=401, error_code="AUTH_ERROR")

class AuthorizationException(APIException):
    """Authorization error"""
    def __init__(self, detail: str = "Not authorized"):
        super().__init__(detail, status_code=403, error_code="FORBIDDEN")

class NotFoundException(APIException):
    """Resource not found"""
    def __init__(self, detail: str = "Resource not found"):
        super().__init__(detail, status_code=404, error_code="NOT_FOUND")

class ValidationException(APIException):
    """Validation error"""
    def __init__(self, detail: str):
        super().__init__(detail, status_code=422, error_code="VALIDATION_ERROR")

class RateLimitException(APIException):
    """Rate limit exceeded"""
    def __init__(self):
        super().__init__("Rate limit exceeded", status_code=429, error_code="RATE_LIMITED")
