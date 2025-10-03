from models.book import Book


class EBook(Book):
    """Represents an electronic book."""
    def __init__(self, title: str, author: str, genre: str, pages: int, file_size: float):
        super().__init__(title, author, genre, pages)
        self.file_size = file_size  # in MB

    @classmethod
    def create_from_dict(cls, data: dict):
        """Creates an EBook instance from a dictionary."""
        base_book = super().create_from_dict(data)
        # Create new instance to ensure correct type and attributes
        return cls(
            title=base_book.title,
            author=base_book.author,
            genre=base_book.genre,
            pages=base_book._pages,
            file_size=data.get('file_size', 0.0) # Assuming file_size is provided
        )

    def __str__(self) -> str:
        return f"{super().__str__()} (EBook, {self.file_size} MB)"