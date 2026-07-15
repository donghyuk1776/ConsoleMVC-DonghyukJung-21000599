from model.library import Library
from view.library_view import LibraryView
from controller.library_controller import LibraryController


def main():
    model = Library()
    view = LibraryView()
    controller = LibraryController(model, view)
    controller.run()


if __name__ == "__main__":
    main()
