class LibraryView:
    def show_menu(self):
        print("\n=== Library PoC ===")
        print("1. List books")
        print("2. Add book")
        print("3. Remove book")
        print("4. Borrow book")
        print("5. Return book")
        print("0. Exit")

    def prompt(self, message):
        return input(message)

    def show_books(self, books):
        if not books:
            print("(no books)")
            return
        for book in books:
            status = "available" if book.available else "borrowed"
            print(f"[{book.book_id}] {book.title} - {book.author} ({status})")

    def show_message(self, message):
        print(message)
