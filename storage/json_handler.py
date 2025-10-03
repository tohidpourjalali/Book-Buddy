import json
import datetime
from typing import List, Dict, Any
from models.book import Book
from models.ebook import EBook
from models.audiobook import AudioBook


class JSONHandler:
    """Handles saving/loading books to/from JSON format."""
    @staticmethod
    def serialize_book(book: Book) -> Dict[str, Any]:
        """Converts a Book instance to a dictionary."""
        data = {
            "type": type(book).__name__,
            "title": book.title,
            "author": book.author,
            "genre": book.genre,
            "pages": book._pages, # Accessing protected attribute
            "date_added": book.date_added.isoformat(),
            # Note: _pages_read is internal state, might not be serialized
        }
        if isinstance(book, EBook):
            data["file_size"] = book.file_size
        elif isinstance(book, AudioBook):
            data["duration"] = book.duration
        return data

    @staticmethod
    def deserialize_book(data: Dict[str, Any]) -> Book:
        """Creates a Book instance from a dictionary."""
        book_type = data.pop("type", "Book")
        # Ensure date_added is parsed correctly if needed, but not passed to constructor directly here
        # We'll reconstruct it after creation or handle it specially
        date_added_str = data.pop("date_added", None)

        if book_type == "EBook":
            book = EBook(**data)
        elif book_type == "AudioBook":
            book = AudioBook(**data)
        else: # Default to Book
            book = Book(**data)

        if date_added_str:
            book.date_added = datetime.datetime.fromisoformat(date_added_str)
        return book

    @staticmethod
    def save_books(books: List[Book], filename: str) -> None:
        """Saves a list of books to a JSON file."""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump([JSONHandler.serialize_book(book) for book in books], f, indent=4, ensure_ascii=False)

    @staticmethod
    def load_books(filename: str) -> List[Book]:
        """Loads a list of books from a JSON file."""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                data_list = json.load(f)
                return [JSONHandler.deserialize_book(data) for data in data_list]
        except FileNotFoundError:
            return [] # Return empty list if file not found
