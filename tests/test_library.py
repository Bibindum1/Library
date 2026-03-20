import pytest
from src.library import Library

@pytest.mark.parametrize("title,author", [
    ("Книга A", "Автор A"),
    ("1984", "Оруэлл"),
    ("Война и мир", "Толстой"),
    ("Test Book", "Test Author")
])
def test_add_book_valid(empty_library, title, author):
    empty_library.add_book(title, author)
    assert empty_library.get_available_count() == 1
    assert empty_library.get_book_info(title) is not None

@pytest.mark.parametrize("title,author,expected_error", [
    ("", "Автор", "Название и автор должны быть непустыми строками"),
    (None, "Автор", "Название и автор должны быть непустыми строками"),
    ("Книга", "", "Название и автор должны быть непустыми строками"),
    ("Книга", None, "Название и автор должны быть непустыми строками"),
    pytest.param("1984", "Оруэлл", "Книга уже существует",
                marks=pytest.mark.xfail(raises=ValueError))
])
def test_add_book_invalid(empty_library, title, author, expected_error):
    if "уже существует" in expected_error:
        empty_library.add_book("1984", "Оруэлл")
    with pytest.raises(ValueError, match=expected_error):
        empty_library.add_book(title, author)

@pytest.mark.parametrize("setup,expected_count", [
    (lambda l: None, 0),
    (lambda l: l.add_book("A", "Author"), 1),
    (lambda l: [l.add_book(f"Book{i}", f"Author{i}") for i in range(2)], 2),
    (lambda l: [l.add_book(f"Book{i}", f"Author{i}") for i in range(3)]
              and l.issue_book("Book0"), 2),
])
def test_get_available_count(empty_library, setup, expected_count):
    setup(empty_library)
    assert empty_library.get_available_count() == expected_count

def test_library_readonly_id_1(library_readonly):
    print(f"ID библиотеки (только чтение): {id(library_readonly)}")
    assert library_readonly.get_available_count() == 5

def test_library_readonly_id_2(empty_library, library_readonly):
    print(f"ID библиотеки (только чтение): {id(library_readonly)}")
    assert library_readonly.get_available_count() == 5

def test_empty_library_id_1(empty_library):
    print(f"ID пустой библиотеки: {id(empty_library)}")
    assert empty_library.get_available_count() == 0

def test_empty_library_id_2(empty_library):
    print(f"ID пустой библиотеки: {id(empty_library)}")
    assert empty_library.get_available_count() == 0

def test_library_issue_book(library):
    assert library.get_available_count() == 3
    library.issue_book("1984")
    assert library.get_available_count() == 2
    assert library.get_issued_count() == 1

def test_library_return_book(library):
    library.issue_book("Война и мир")
    library.return_book("Война и мир")
    assert library.get_available_count() == 3

def test_library_issue_return_cycle(library):
    library.issue_book("1984")
    library.return_book("1984")
    assert library.get_book_info("1984")['available'] == True

def test_issued_count(empty_library):
    empty_library.add_book("Test", "Author")
    empty_library.issue_book("Test")
    assert empty_library.get_issued_count() == 1

def test_get_book_info(library_readonly):
    info = library_readonly.get_book_info("Книга1")
    assert info is not None
    assert info['author'] == 'Автор1'
