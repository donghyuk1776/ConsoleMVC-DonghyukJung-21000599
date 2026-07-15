from model.book import Book
from view.library_view import LibraryView


class TestShowBooks:
    def test_show_books_empty_prints_placeholder(self, capsys):
        view = LibraryView()
        view.show_books([])
        captured = capsys.readouterr()
        assert "(no books)" in captured.out

    def test_show_books_prints_each_book_with_status(self, capsys):
        view = LibraryView()
        books = [
            Book(1, "Clean Code", "Robert C. Martin", available=True),
            Book(2, "The Pragmatic Programmer", "Andrew Hunt", available=False),
        ]
        view.show_books(books)
        captured = capsys.readouterr()
        assert "[1] Clean Code - Robert C. Martin (available)" in captured.out
        assert "[2] The Pragmatic Programmer - Andrew Hunt (borrowed)" in captured.out


class TestPrompt:
    def test_prompt_returns_input_value(self, monkeypatch):
        view = LibraryView()
        monkeypatch.setattr("builtins.input", lambda message: "user-input")
        assert view.prompt("Enter: ") == "user-input"


class TestShowMessage:
    def test_show_message_prints_message(self, capsys):
        view = LibraryView()
        view.show_message("hello")
        captured = capsys.readouterr()
        assert "hello" in captured.out
