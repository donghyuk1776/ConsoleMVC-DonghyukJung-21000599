import json

import pytest

from model.book import Book
from model.library import Library


@pytest.fixture
def data_path(tmp_path):
    return str(tmp_path / "books.json")


@pytest.fixture
def empty_library(data_path):
    return Library(data_path=data_path)


@pytest.fixture
def seeded_library(data_path):
    initial = [
        {"book_id": 1, "title": "Clean Code", "author": "Robert C. Martin", "available": True},
        {"book_id": 2, "title": "The Pragmatic Programmer", "author": "Andrew Hunt", "available": False},
    ]
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(initial, f)
    return Library(data_path=data_path)


class TestBook:
    def test_to_dict(self):
        book = Book(1, "Title", "Author", available=False)
        assert book.to_dict() == {
            "book_id": 1,
            "title": "Title",
            "author": "Author",
            "available": False,
        }

    def test_from_dict(self):
        data = {"book_id": 2, "title": "T", "author": "A", "available": False}
        book = Book.from_dict(data)
        assert (book.book_id, book.title, book.author, book.available) == (2, "T", "A", False)

    def test_from_dict_defaults_available_true(self):
        data = {"book_id": 3, "title": "T", "author": "A"}
        book = Book.from_dict(data)
        assert book.available is True


class TestLibraryLoad:
    def test_load_missing_file_results_in_empty_list(self, data_path):
        library = Library(data_path=data_path)
        assert library.list_books() == []

    def test_load_existing_file(self, seeded_library):
        books = seeded_library.list_books()
        assert len(books) == 2
        assert books[0].title == "Clean Code"
        assert books[1].available is False


class TestLibraryAddBook:
    def test_add_book_assigns_incrementing_id(self, empty_library):
        book1 = empty_library.add_book("Book One", "Author One")
        book2 = empty_library.add_book("Book Two", "Author Two")
        assert book1.book_id == 1
        assert book2.book_id == 2

    def test_add_book_persists_to_disk(self, empty_library, data_path):
        empty_library.add_book("Book One", "Author One")
        with open(data_path, "r", encoding="utf-8") as f:
            raw = json.load(f)
        assert raw == [{"book_id": 1, "title": "Book One", "author": "Author One", "available": True}]

    def test_add_book_after_removal_reuses_next_id_correctly(self, seeded_library):
        seeded_library.remove_book(2)
        book = seeded_library.add_book("New Book", "New Author")
        assert book.book_id == 2


class TestLibraryRemoveBook:
    def test_remove_existing_book(self, seeded_library):
        assert seeded_library.remove_book(1) is True
        assert seeded_library.find_book(1) is None

    def test_remove_missing_book_returns_false(self, seeded_library):
        assert seeded_library.remove_book(999) is False

    def test_remove_does_not_rewrite_file_when_not_found(self, seeded_library, data_path):
        with open(data_path, "r", encoding="utf-8") as f:
            before = f.read()
        seeded_library.remove_book(999)
        with open(data_path, "r", encoding="utf-8") as f:
            after = f.read()
        assert before == after


class TestLibraryFindAndList:
    def test_find_book_found(self, seeded_library):
        book = seeded_library.find_book(1)
        assert book is not None
        assert book.title == "Clean Code"

    def test_find_book_not_found(self, seeded_library):
        assert seeded_library.find_book(999) is None

    def test_list_books_returns_copy(self, seeded_library):
        books = seeded_library.list_books()
        books.append(Book(999, "X", "Y"))
        assert seeded_library.find_book(999) is None


class TestLibraryBorrowReturn:
    def test_borrow_available_book_succeeds(self, seeded_library):
        assert seeded_library.borrow_book(1) is True
        assert seeded_library.find_book(1).available is False

    def test_borrow_already_borrowed_book_fails(self, seeded_library):
        assert seeded_library.borrow_book(2) is False

    def test_borrow_missing_book_fails(self, seeded_library):
        assert seeded_library.borrow_book(999) is False

    def test_return_borrowed_book_succeeds(self, seeded_library):
        assert seeded_library.return_book(2) is True
        assert seeded_library.find_book(2).available is True

    def test_return_available_book_fails(self, seeded_library):
        assert seeded_library.return_book(1) is False

    def test_return_missing_book_fails(self, seeded_library):
        assert seeded_library.return_book(999) is False
