# py: define a custom exception hierarchy and handle them with try/except

class AppError(Exception):
    """Base class for application-specific exceptions."""


class ValidationError(AppError):
    """Raised when input validation fails."""


class DatabaseError(AppError):
    """Raised when a database operation fails."""


def risky_operation(case: str):
    if case == "validation":
        raise ValidationError("Invalid input provided!")
    elif case == "db":
        raise DatabaseError("Database connection failed!")
    else:
        return "Operation successful."


def main():
    cases = ["ok", "validation", "db"]

    for c in cases:
        try:
            result = risky_operation(c)
            print(f"Result for {c!r}: {result}")
        except ValidationError as ve:
            print(f"Validation error handled: {ve}")
        except DatabaseError as de:
            print(f"Database error handled: {de}")
        except AppError as ae:
            print(f"General app error: {ae}")
        except Exception as e:
            print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()
