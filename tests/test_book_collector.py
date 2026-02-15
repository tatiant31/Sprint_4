import pytest

from main import BooksCollector

class TestBooksCollector:

#Тестируем add_new_book
    @pytest.mark.parametrize("book_name1, book_name2", [
        ("Книга1", "Книга2"),
        ("Война и мир", "Преступление и наказание"),
        ("A", "B"),
        ])
    # Позитивный тест - добавление двух книг с разными названиями
    def test_add_new_book_add_two_books(self, collector, book_name1, book_name2):
        # добавляем две книги
        collector.add_new_book(book_name1)
        collector.add_new_book(book_name2)
        # проверяем, что добавилось именно две
        assert len(collector.get_books_genre()) == 2

    #Проверка, что добавить книгу без имени нельзя
    def test_add_new_book_empty_name(self, collector):
        collector.add_new_book("")
        assert "" not in collector.books_genre

    #Одну и ту же книгу можно добавить только один раз.
    def test_add_new_book_twice(self, collector):
        collector.add_new_book("Книга1")
        collector.add_new_book("Книга1")
        # Только одна запись
        assert len(collector.books_genre) == 1

    #Нельзя добавить книгу с нулевой длиной
    #Нельзя добавить книгу с названием более 40 символов
    @pytest.mark.parametrize("invalid_name", [
            "",  # пустая строка
            "A" * 41,  # 41 символ (превышает лимит)
            "A" * 100,  # очень длинное название
        ])
    def test_add_new_book_invalid_name(self, collector, invalid_name):
        collector.add_new_book(invalid_name)
        assert invalid_name not in collector.books_genre

#Тестируем set_book_genre
    @pytest.mark.parametrize("genre", [
        "Фантастика",
        "Ужасы",
        "Детективы"
    ])
    #Добавляем книгу с валидным жанром
    def test_set_genre_success(self, collector, genre):
        book_name="Книга1"
        collector.add_new_book(book_name)
        # есть в self.genre
        collector.set_book_genre(book_name, genre)
        # жанр установился
        assert collector.books_genre[book_name] == genre

    #Добавляем книгу и устанавливаем несуществующий жанр
    @pytest.mark.parametrize("invalid_genre", [
        "Романтика",  # несуществующий жанр
        "фантастика",  # регистр не совпадает
        "",  # пустой жанр
        "Смешная мелодрама",  # вымышленный жанр
        ])
    def test_set_genre_invalid_genre(self, collector, invalid_genre):
        book_name = "Книга1"
        collector.add_new_book(book_name)
        # Нет в self.genre
        collector.set_book_genre(book_name, invalid_genre)
        # Нельзя установить невалидный жанр (остаётся пустая строка)"""
        assert collector.books_genre[book_name] == ''

#Тестируем get_book_genre
    @pytest.mark.parametrize("book_name, genre", [
        ("Книга1", "Фантастика"),
        ("Книга2", "Ужасы")
        ])
    # Получение жанра существующей книги с установленным жанром
    def test_get_book_genre_exists_with_genre(self, collector, book_name, genre):
       collector.add_new_book(book_name)
       collector.set_book_genre(book_name, genre)
       assert collector.get_book_genre(book_name) == genre

    # Получение пустого жанра для новой книги(новая книга без жанра + пустой жанр)
    @pytest.mark.parametrize("book_name, genre", [
        ("Книга3", "")
    ])
    def test_get_book_genre_empty(self, collector, book_name, genre):
        collector.add_new_book(book_name)
        collector.set_book_genre(book_name, genre)  # Устанавливаем ""
        assert collector.get_book_genre(book_name) == genre

    # Запрос пустого имени книги
    @pytest.mark.parametrize("nonexistent_book", [
        "Несуществующая книга",
        ""
        ])
    def test_get_book_genre_nonexistent(self, collector, nonexistent_book):
       assert collector.get_book_genre(nonexistent_book) is None

#Тестируем get_books_with_specific_genre
    # Получение книг определенного жанра
    def test_get_books_with_specific_genre(self, collector):
        collector.add_new_book("Книга1")
        collector.add_new_book("Книга2")
        collector.set_book_genre("Книга1", "Фантастика")
        collector.set_book_genre("Книга2", "Фантастика")
        collector.add_new_book("Книга3")
        collector.set_book_genre("Книга3", "Детективы")
        fantasy_books = collector.get_books_with_specific_genre("Фантастика")
        assert len(fantasy_books) == 2

#Тестируем get_books_for_children
    #получение книг для детей
    @pytest.mark.parametrize("book_name, genre", [
        ("Детская книга", "Мультфильмы"),
        ("Фантастика для всех", "Фантастика")
        ])
    #Получение книг для детей
    def test_get_books_for_children(self, collector,book_name, genre):
        collector.add_new_book(book_name)
        collector.set_book_genre(book_name, genre)
        children_books = collector.get_books_for_children()
        assert book_name in children_books

    #Книги с жанрами 18+ отсутствуют в списке для детей
    @pytest.mark.parametrize("book_name, genre", [
        ("Ужасы для взрослых", "Ужасы"),
        ("Детектив", "Детективы"),
    ])
    def test_books_for_children_absent(self, collector, book_name, genre):
        collector.add_new_book(book_name)
        collector.set_book_genre(book_name, genre)
        children_books = collector.get_books_for_children()
        assert book_name not in children_books

#Тестируем  add_book_in_favorites
    #Добавление книги в избранное
    @pytest.mark.parametrize("book_name", [
        "Книга1",
        "Война и мир",
        "A" * 40,
        ])
    def test_add_book_in_favorites(self, collector,book_name):
        collector.add_new_book(book_name)
        collector.add_book_in_favorites(book_name)
        assert book_name in collector.get_list_of_favorites_books()

    #Добавление одной и той же книги в избранные
    def test_add_duplicate_to_favorites(self, collector):
       collector.add_new_book("Книга1")
       collector.add_book_in_favorites("Книга1")
       collector.add_book_in_favorites("Книга1")
       assert collector.get_list_of_favorites_books() == ["Книга1"]

    #Удаление книги из избранного
    def test_delete_book_from_favorites(self, collector):
        collector.add_new_book("Книга1")
        collector.add_book_in_favorites("Книга1")
        collector.delete_book_from_favorites("Книга1")
        assert collector.get_list_of_favorites_books() == []