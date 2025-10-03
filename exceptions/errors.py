class BookNotFoundError(Exception):
    """Raised when a book is not found."""
    pass

class InvalidLogError(Exception):
    """Raised when a reading log is invalid."""
    pass