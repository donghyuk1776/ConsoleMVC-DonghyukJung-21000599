import json
import os

from model.book import Book

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "books.json")


class Library:
    def __init__(self, data_path=DATA_PATH):
        self.data_path = data_path
        self.books = []
        self.load()

    def load(self):
        if not os.path.exists(self.data_path):
            self.books = []
            return
        with open(self.data_path, "r", encoding="utf-8") as f:
            raw = json.load(f)
        self.books = [Book.from_dict(item) for item in raw]

    def save(self):
        os.makedirs(os.path.dirname(self.data_path), exist_ok=True)
        with open(self.data_path, "w", encoding="utf-8") as f:
            json.dump([book.to_dict() for book in self.books], f, ensure_ascii=False, indent=2)

    def add_book(self, title, author):
        next_id = max([b.book_id for b in self.books], default=0) + 1
        book = Book(next_id, title, author)
        self.books.append(book)
        self.save()
        return book

    def remove_book(self, book_id):
        before = len(self.books)
        self.books = [b for b in self.books if b.book_id != book_id]
        removed = len(self.books) != before
        if removed:
            self.save()
        return removed

    def find_book(self, book_id):
        return next((b for b in self.books if b.book_id == book_id), None)

    def list_books(self):
        return list(self.books)

    def borrow_book(self, book_id):
        book = self.find_book(book_id)
        if book and book.available:
            book.available = False
            self.save()
            return True
        return False

    def return_book(self, book_id):
        book = self.find_book(book_id)
        if book and not book.available:
            book.available = True
            self.save()
            return True
        return False
