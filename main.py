import sys
from models.book import Book
from models.ebook import EBook
from models.audiobook import AudioBook
from models.reading_log import ReadingLog
from services.reading_tracker import ReadingTracker
from services.progress_manager import ProgressManager
from storage.data_exporter import DataExporter
from exceptions.errors import BookNotFoundError, InvalidLogError


def main():
    """Main CLI loop for BookBuddy."""
    tracker = ReadingTracker()
    progress_manager = ProgressManager(tracker)

    # Pre-populate with an example book for demonstration
    # tracker.add_book(Book("The Hobbit", "J.R.R. Tolkien", "Fantasy", 310))

    while True:
        print("\n📚 Welcome to BookBuddy!")
        print("Track your reading, log progress, and manage your personal library.\n")
        print("Main Menu:")
        print("1. Add a new book")
        print("2. View all books")
        print("3. Log reading progress")
        print("4. View reading progress")
        print("5. Export book data")
        print("6. Import book data")
        print("7. Exit")

        choice = input("\nEnter your choice (1-7): ").strip()

        if choice == '1':
            print("\n📘 Add a New Book")
            title = input("Enter book title: ").strip()
            author = input("Enter author name: ").strip()
            genre = input("Enter genre: ").strip()
            try:
                pages = int(input("Enter total pages: ").strip())
                # Simple example: assume all added books are regular Books
                # Could extend to ask for type and specific attributes
                book = Book(title, author, genre, pages)
                tracker.add_book(book)
                print(f"\n✅ Book '{title}' added successfully!")
            except ValueError:
                print("Invalid input for pages. Please enter a number.")

        elif choice == '2':
            print("\n📚 Your Library:")
            books = tracker.get_all_books()
            if not books:
                print("No books in the library.")
            else:
                for i, book in enumerate(books, 1):
                    print(f"{i}. {book}")

        elif choice == '3':
            print("\n📖 Log Reading Progress")
            title = input("Enter book title: ").strip()
            try:
                pages_read = int(input("Enter pages read: ").strip())
                notes = input("Enter notes (optional): ").strip()
                log = ReadingLog(title, pages_read, notes=notes)
                tracker.log_reading_progress(log)
                print("\n✅ Reading log added!")
            except ValueError:
                print("Invalid input for pages read. Please enter a number.")
            except BookNotFoundError as e:
                print(f"Error: {e}")

        elif choice == '4':
            print("\n📈 Reading Progress:")
            report = progress_manager.get_progress_report()
            if not report:
                print("No books to show progress for.")
            else:
                for title, progress_str in report.items():
                    print(f"{title} - {progress_str}")

        elif choice == '5':
            print("\n📤 Export Book Data")
            print("Choose format:")
            print("1. JSON")
            print("2. Pickle")
            format_choice = input("Enter choice (1-2): ").strip()
            filename = input("Enter filename: ").strip()
            format_type = 'json' if format_choice == '1' else 'pickle' if format_choice == '2' else None
            if format_type:
                success = DataExporter.export_data(tracker.get_all_books(), filename, format_type)
                if success:
                    print(f"\n✅ Data exported to '{filename}'")
                else:
                    print("\n❌ Export failed.")
            else:
                print("Invalid format choice.")

        elif choice == '6':
            print("\n📥 Import Book Data")
            filename = input("Enter filename: ").strip()
            # Assume JSON for simplicity, could ask format
            try:
                books = DataExporter.import_data(filename, 'json')
                # Add imported books to tracker (simple replace or merge logic needed)
                # This example replaces the current library
                tracker.books = {book.title: book for book in books}
                print("\n✅ Books imported successfully!")
            except Exception as e:
                print(f"Error importing books: {e}")

        elif choice == '7':
            print("Exiting BookBuddy. Goodbye!")
            sys.exit(0)

        else:
            print("Invalid choice. Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()
