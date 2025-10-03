from models.book import Book


class AudioBook(Book):
    """Represents an audiobook."""
    def __init__(self, title: str, author: str, genre: str, pages: int, duration: float):
        super().__init__(title, author, genre, pages)
        self.duration = duration  # in hours

    @classmethod
    def create_from_dict(cls, data: dict):
        """Creates an AudioBook instance from a dictionary."""
        base_book = super().create_from_dict(data)
        # Create new instance to ensure correct type and attributes
        return cls(
            title=base_book.title,
            author=base_book.author,
            genre=base_book.genre,
            pages=base_book._pages,
            duration=data.get('duration', 0.0) # Assuming duration is provided
        )

    def __str__(self) -> str:
        return f"{super().__str__()} (AudioBook, {self.duration} hrs)"
