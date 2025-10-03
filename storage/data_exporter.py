from typing import List
from models.book import Book
from storage.json_handler import JSONHandler
from storage.pickle_handler import PickleHandler


class DataExporter:
    """Exports book data using different handlers."""
    @staticmethod
    def export_data(books: List[Book], filename: str, format_type: str = 'json') -> bool:
        """Exports books based on the specified format."""
        try:
            if format_type.lower() == 'json':
                JSONHandler.save_books(books, filename)
            elif format_type.lower() == 'pickle':
                PickleHandler.save_books(books, filename)
            else:
                raise ValueError(f"Unsupported export format: {format_type}")
            return True
        except Exception as e:
            print(f"Error exporting data: {e}")
            return False

    @staticmethod
    def import_data(filename: str, format_type: str = 'json') -> List[Book]:
        """Imports books based on the specified format."""
        try:
            if format_type.lower() == 'json':
                return JSONHandler.load_books(filename)
            elif format_type.lower() == 'pickle':
                return PickleHandler.load_books(filename)
            else:
                raise ValueError(f"Unsupported import format: {format_type}")
        except Exception as e:
            print(f"Error importing data: {e}")
            return []
