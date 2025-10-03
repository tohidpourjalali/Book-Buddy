import pickle
from typing import List
from models.book import Book


class PickleHandler:
    """Handles saving/loading books to/from Pickle format."""
    @staticmethod
    def save_books(books: List[Book], filename: str) -> None:
        """Saves a list of books to a pickle file."""
        with open(filename, 'wb') as f:
            pickle.dump(books, f)

    @staticmethod
    def load_books(filename: str) -> List[Book]:
        """Loads a list of books from a pickle file."""
        try:
            with open(filename, 'rb') as f:
                return pickle.load(f)
        except FileNotFoundError:
            return [] # Return empty list if file not found
