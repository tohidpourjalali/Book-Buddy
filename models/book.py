import datetime
from typing import Optional


class Book:
    """Represents a generic book."""
    def __init__(self, title: str, author: str, genre: str, pages: int):
        self.title = title
        self.author = author
        self.genre = genre
        self._pages = pages  # Protected attribute
        self.date_added = datetime.datetime.now()
        self._pages_read = 0  # Private attribute for mangling example

    @property
    def reading_progress(self) -> float:
        """Calculates the reading progress as a percentage."""
        if self._pages <= 0:
            return 0.0
        return (self._pages_read / self._pages) * 100

    @classmethod
    def create_from_dict(cls, data: dict):
        """Creates a Book instance from a dictionary."""
        # This is a basic implementation; subclasses might override or extend this.
        # For simplicity, assuming all required keys are present.
        return cls(
            title=data['title'],
            author=data['author'],
            genre=data['genre'],
            pages=data['pages']
        )

    @staticmethod
    def is_valid_book_data(data: dict) -> bool:
        """Validates if the provided data is suitable for creating a Book."""
        required_keys = {'title', 'author', 'genre', 'pages'}
        return required_keys.issubset(data.keys()) and isinstance(data.get('pages', None), int) and data['pages'] > 0

    def __str__(self) -> str:
        return f"{self.title} by {self.author}[{self.genre}]- {self._pages} pages"
