import datetime
from typing import Optional


class ReadingLog:
    """Represents a log entry for reading progress."""
    def __init__(self, book_title: str, pages_read: int, date: Optional[datetime.datetime] = None, notes: str = ""):
        self.book_title = book_title
        self.pages_read = pages_read
        self.date = date or datetime.datetime.now()
        self.notes = notes

    def __str__(self) -> str:
        return f"Log for '{self.book_title}': {self.pages_read} pages on {self.date.strftime('%Y-%m-%d %H:%M')}"
