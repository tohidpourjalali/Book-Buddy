from typing import List, Dict, Optional
from models.book import Book
from models.reading_log import ReadingLog
from exceptions.errors import BookNotFoundError


class ReadingTracker:
    """Manages the collection of books and reading logs."""
    def __init__(self):
        self.books: Dict[str, Book] = {} # title -> Book instance
        self.logs: List[ReadingLog] = []

    def add_book(self, book: Book) -> None:
        """Adds a book to the library."""
        self.books[book.title] = book

    def find_book(self, title: str) -> Book:
        """Finds a book by title."""
        if title not in self.books:
            raise BookNotFoundError(f"Book '{title}' not found in the library.")
        return self.books[title]

    def get_all_books(self) -> List[Book]:
        """Returns a list of all books."""
        return list(self.books.values())

    def log_reading_progress(self, log: ReadingLog) -> None:
        """Logs reading progress for a book."""
        # Optional: Validate if book exists
        # self.find_book(log.book_title)
        self.logs.append(log)
        # Update the book's pages read (simple approach, could be more complex)
        try:
            book = self.find_book(log.book_title)
            # This is a simplification. Real logic might aggregate logs.
            # For this exercise, we'll just set the last logged pages as read.
            # A better approach would sum relevant logs.
            book._pages_read = log.pages_read # Simplified update
        except BookNotFoundError:
            pass # Log exists even if book is later removed

    def get_logs_for_book(self, title: str) -> List[ReadingLog]:
        """Gets all logs for a specific book."""
        return [log for log in self.logs if log.book_title == title]
