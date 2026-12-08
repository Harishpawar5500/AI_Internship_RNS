from library_app import Library


def test_add_and_search_book():
    library = Library()
    library.add_book("Dune", "Frank Herbert", 1965)
    library.add_book("1984", "George Orwell", 1949)

    results = library.search("orwell")

    assert len(results) == 1
    assert results[0].title == "1984"


def test_remove_book():
    library = Library()
    library.add_book("Dune", "Frank Herbert", 1965)
    library.add_book("Emma", "Jane Austen", 1815)

    removed = library.remove_book("Emma")

    assert removed is True
    assert len(library.books) == 1
    assert library.books[0].title == "Dune"


def test_save_and_load_json(tmp_path):
    library = Library()
    library.add_book("Dune", "Frank Herbert", 1965)
    library.add_book("1984", "George Orwell", 1949)

    file_path = tmp_path / "books.json"
    library.save(str(file_path))

    loaded_library = Library()
    loaded = loaded_library.load(str(file_path))

    assert loaded is True
    assert len(loaded_library.books) == 2
    assert loaded_library.books[0].title == "Dune"
