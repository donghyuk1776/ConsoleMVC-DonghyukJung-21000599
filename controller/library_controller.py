class LibraryController:
    def __init__(self, model, view):
        self.model = model
        self.view = view

    def run(self):
        actions = {
            "1": self.list_books,
            "2": self.add_book,
            "3": self.remove_book,
            "4": self.borrow_book,
            "5": self.return_book,
        }
        while True:
            self.view.show_menu()
            choice = self.view.prompt("Select: ")
            if choice == "0":
                break
            action = actions.get(choice)
            if action:
                action()
            else:
                self.view.show_message("Invalid choice.")

    def list_books(self):
        self.view.show_books(self.model.list_books())

    def add_book(self):
        title = self.view.prompt("Title: ")
        author = self.view.prompt("Author: ")
        book = self.model.add_book(title, author)
        self.view.show_message(f"Added book [{book.book_id}] {book.title}")

    def remove_book(self):
        book_id = int(self.view.prompt("Book ID to remove: "))
        removed = self.model.remove_book(book_id)
        self.view.show_message("Removed." if removed else "Book not found.")

    def borrow_book(self):
        book_id = int(self.view.prompt("Book ID to borrow: "))
        ok = self.model.borrow_book(book_id)
        self.view.show_message("Borrowed." if ok else "Book unavailable or not found.")

    def return_book(self):
        book_id = int(self.view.prompt("Book ID to return: "))
        ok = self.model.return_book(book_id)
        self.view.show_message("Returned." if ok else "Book was not borrowed or not found.")
