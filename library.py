"""Mini Library Manager"""

import json
from pathlib import Path

LIBRARY_FILE = Path(__file__).with_name("library.json")


def load_library():
    """Load the library from its JSON file."""
    if not LIBRARY_FILE.exists():
        return {}

    try:
        with LIBRARY_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except (json.JSONDecodeError, OSError) as error:
        print(f"Could not load the library: {error}")
        return {}

    return data if isinstance(data, dict) else {}


def save_library():
    """Save the library to its JSON file."""
    try:
        with LIBRARY_FILE.open("w", encoding="utf-8") as file:
            json.dump(library, file, indent=4)
    except OSError as error:
        print(f"Could not save the library: {error}")


library = load_library()


#  Functions for library operations:
# Add, borrow, return, and view books
#  standardize input casing and handle errors, ususally formatting
def add_book():
    """Add a new book to the library if it does not already exist."""
    # Standardize title casing
    title = input("Enter book title: ").strip().title()
    # Standardize author casing (under)
    author = input("Enter book author: ").strip().title()
    if title in library:  # error handling for existing book
        print(f"The book '{title}' already exists in the library.")
    else:  # add book with author and set status to Available
        library[title] = {"author": author, "status": "Available"}
        save_library()
        print(f"'{title}' by {author} added to the library.")


def borrow_book():
    """Borrow a book from the library if it is available."""
    title = input("Enter the title of the book to borrow: ").strip().title()
    if title in library:
        if library[title]["status"] == "Available":  # check availability
            library[title]["status"] = "Borrowed"  # update status
            save_library()
            print(f"You have borrowed '{title}'.")  # confirm borrowing
        else:
            # already borrowed
            print(f"Sorry, '{title}' is currently borrowed.")
    else:
        # book not found
        print(f"The book '{title}' does not exist in the library.")


def return_book():
    """Return a borrowed book to the library."""
    title = input("Enter the title of the book to return: ").strip().title()
    if title in library:
        if library[title]["status"] == "Borrowed":  # check if it was borrowed
            library[title]["status"] = "Available"  # update status
            save_library()
            print(f"You have returned '{title}'.")  # confirm return
        else:
            print(f"The book '{title}' was not borrowed.")  # was not borrowed
    else:
        # book not found
        print(f"The book '{title}' does not exist in the library.")


def view_inventory():
    """Display all books in the library with their status."""
    if not library:
        print("The library is empty.")  # no books
    else:
        print("\n--- Library Inventory ---")  # header
        for title, info in library.items():  # iterate and display
            print(
                f"Title: {title} | Author: {info['author']} | "
                f"Status: {info['status']}"  # line split to avoid line error
            )


def main():
    """Main menu loop for the mini library manager."""
    while True:
        print("\n--- Mini Library Manager ---")
        print("1. Add Book")
        print("2. Borrow Book")
        print("3. Return Book")
        print("4. View Inventory")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_book()
        elif choice == "2":
            borrow_book()
        elif choice == "3":
            return_book()
        elif choice == "4":
            view_inventory()
        elif choice == "5":
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


# Run the main function if this script is executed directly


if __name__ == "__main__":
    main()
