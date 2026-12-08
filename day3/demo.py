
from library_app import Book, Library


def main() -> None:
    # Step 3: create and inspect one Book
    book = Book("Harry Potter", "Hardy Herbert", 1995)
    print(book)
    print("Title is:", book.title)

    # Step 4: add, search and remove books
    library = Library()
    library.add_book("Dune", "Frank Herbert", 1965)
    library.add_book("1984", "George Orwell", 1949)
    library.add_book("Emma", "Jane Austen", 1815)
    library.add_book("Harry Potter", "Hardy Herbert", 1995)

    print("\nAll books:")
    for b in library.books:
        print(" -", b)

    print("\nSearch for 'orwell':")
    for b in library.search("orwell"):
        print(" -", b)

    library.remove_book("Emma")
    print("\nAfter removing Emma:", len(library.books), "books left")

    # Step 5: save to JSON and load it back
    library.save("day3/books.json")
    with open("day3/books.json", "r", encoding="utf-8") as f:
        print("\nbooks.json contents:")
        print(f.read())

    new_library = Library()
    loaded = new_library.load("books.json")
    print("\nLoaded successfully:", loaded)
    for b in new_library.books:
        print(" -", b)

    # Step 6: handle errors gracefully
    print("\nLoading a file that does not exist:")
    library.load("no_such_file.json")

    print("\nAdding a book with a bad year:")
    try:
        library.add_book("Broken", "Nobody", "nineteen")
    except ValueError as e:
        print("Caught error:", e)
    finally:
        print("This line always runs.")

    print("\nAdding a book with no title:")
    try:
        library.add_book("", "Someone", 2000)
    except ValueError as e:
        print("Caught error:", e)


if __name__ == "__main__":
    main()
