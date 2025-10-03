from typing import Dict
from models.book import Book
from services.reading_tracker import ReadingTracker


class ProgressManager:
    """Calculates and provides reading progress information."""
    def __init__(self, tracker: ReadingTracker):
        self.tracker = tracker

    def get_progress_report(self) -> Dict[str, str]:
        """Generates a progress report for all books."""
        report = {}
        for book in self.tracker.get_all_books():
            # Use the property defined in Book/EBook/AudioBook
            progress_percent = book.reading_progress
            report[book.title] = f"{book._pages_read}/{book._pages} pages read ({progress_percent:.1f}%)"
        return report