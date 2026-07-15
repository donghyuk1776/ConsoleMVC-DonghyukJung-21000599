from unittest.mock import MagicMock

import pytest

from controller.library_controller import LibraryController
from model.book import Book


@pytest.fixture
def model():
    return MagicMock()


@pytest.fixture
def view():
    return MagicMock()


@pytest.fixture
def controller(model, view):
    return LibraryController(model, view)


class TestRun:
    def test_run_exits_immediately_on_zero(self, controller, view):
        view.prompt.return_value = "0"
        controller.run()
        view.show_menu.assert_called_once()

    def test_run_shows_message_on_invalid_choice_then_exits(self, controller, view):
        view.prompt.side_effect = ["9", "0"]
        controller.run()
        view.show_message.assert_called_once_with("Invalid choice.")

    def test_run_dispatches_to_list_books(self, controller, model, view):
        model.list_books.return_value = []
        view.prompt.side_effect = ["1", "0"]
        controller.run()
        model.list_books.assert_called_once()


class TestListBooks:
    def test_list_books_passes_model_books_to_view(self, controller, model, view):
        books = [Book(1, "T", "A")]
        model.list_books.return_value = books
        controller.list_books()
        view.show_books.assert_called_once_with(books)


class TestAddBook:
    def test_add_book_prompts_and_reports_success(self, controller, model, view):
        view.prompt.side_effect = ["Title", "Author"]
        model.add_book.return_value = Book(5, "Title", "Author")
        controller.add_book()
        model.add_book.assert_called_once_with("Title", "Author")
        view.show_message.assert_called_once_with("Added book [5] Title")


class TestRemoveBook:
    def test_remove_book_success_message(self, controller, model, view):
        view.prompt.return_value = "3"
        model.remove_book.return_value = True
        controller.remove_book()
        model.remove_book.assert_called_once_with(3)
        view.show_message.assert_called_once_with("Removed.")

    def test_remove_book_not_found_message(self, controller, model, view):
        view.prompt.return_value = "3"
        model.remove_book.return_value = False
        controller.remove_book()
        view.show_message.assert_called_once_with("Book not found.")


class TestBorrowBook:
    def test_borrow_book_success_message(self, controller, model, view):
        view.prompt.return_value = "1"
        model.borrow_book.return_value = True
        controller.borrow_book()
        model.borrow_book.assert_called_once_with(1)
        view.show_message.assert_called_once_with("Borrowed.")

    def test_borrow_book_failure_message(self, controller, model, view):
        view.prompt.return_value = "1"
        model.borrow_book.return_value = False
        controller.borrow_book()
        view.show_message.assert_called_once_with("Book unavailable or not found.")


class TestReturnBook:
    def test_return_book_success_message(self, controller, model, view):
        view.prompt.return_value = "1"
        model.return_book.return_value = True
        controller.return_book()
        model.return_book.assert_called_once_with(1)
        view.show_message.assert_called_once_with("Returned.")

    def test_return_book_failure_message(self, controller, model, view):
        view.prompt.return_value = "1"
        model.return_book.return_value = False
        controller.return_book()
        view.show_message.assert_called_once_with("Book was not borrowed or not found.")
