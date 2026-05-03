class CustomExceptionA(Exception):
    def __init__(self, message: str = "Resource conflict or validation error"):
        self.message = message
        self.status_code = 409
        super().__init__(self.message)


class CustomExceptionB(Exception):
    def __init__(self, message: str = "Resource not found"):
        self.message = message
        self.status_code = 404
        super().__init__(self.message)


class UserValidationError(Exception):
    def __init__(self, message: str = "Invalid user data"):
        self.message = message
        self.status_code = 422
        super().__init__(self.message)