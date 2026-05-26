import pytest
from main import BooksCollector

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_genre, который нам возвращает метод get_books_genre, имеет длину 2
        assert len(collector.get_books_genre()) == 2

    # проверяем, что повторное добавление той же книги не увеличивает словарь
    def test_add_new_book_duplicate(self):
        collector = BooksCollector()
        collector.add_new_book('Книга')
        collector.add_new_book('Книга')
        # ожидаем, что длина словаря = 1, так как книга добавилась только один раз
        assert len(collector.get_books_genre()) == 1

    # проверяем граничные значения длины названия книги
    # название длиной 0 символов — книга не добавляется
    # название длиной 1 символ — книга добавляется
    # название длиной 40 символов — книга добавляется
    # название длиной 41 символ — книга не добавляется
    @pytest.mark.parametrize('name, expected', [
        ('', False),
        ('a', True),
        ('a' * 40, True),
        ('a' * 41, False),
    ])
    def test_add_new_book_name_length(self, name, expected):
        collector = BooksCollector()
        collector.add_new_book(name)
        # проверяем, что результат добавления совпадает с ожиданием
        assert (name in collector.get_books_genre()) == expected

    # проверяем установку валидного жанра книге
    def test_set_book_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Книга')
        collector.set_book_genre('Книга', 'Фантастика')
        # ожидаем, что жанр книги изменился на 'Фантастика'
        assert collector.get_book_genre('Книга') == 'Фантастика'

    # проверяем, что установка невалидного жанра не меняет жанр книги
    def test_set_book_genre_invalid_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Книга')
        # 'Роман' отсутствует в списке доступных жанров — установка игнорируется
        collector.set_book_genre('Книга', 'Роман')
        # ожидаем, что жанр остался пустым (значение по умолчанию)
        assert collector.get_book_genre('Книга') == ''

    # проверяем получение списка книг по определённому жанру
    def test_get_books_with_specific_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Книга1')
        collector.add_new_book('Книга2')
        collector.add_new_book('Книга3')
        collector.set_book_genre('Книга1', 'Фантастика')
        collector.set_book_genre('Книга2', 'Ужасы')
        collector.set_book_genre('Книга3', 'Фантастика')
        # ожидаем, что метод вернёт только книги с жанром 'Фантастика'
        assert collector.get_books_with_specific_genre('Фантастика') == ['Книга1', 'Книга3']

    # проверяем, что книги для детей не содержат жанров с возрастным рейтингом
    def test_get_books_for_children(self):
        collector = BooksCollector()
        collector.add_new_book('Книга1')
        collector.add_new_book('Книга2')
        collector.add_new_book('Книга3')
        collector.set_book_genre('Книга1', 'Фантастика')  # нет возрастного рейтинга
        collector.set_book_genre('Книга2', 'Ужасы')       # есть возрастной рейтинг
        collector.set_book_genre('Книга3', 'Комедии')     # нет возрастного рейтинга
        children_books = collector.get_books_for_children()
        # книга с жанром 'Фантастика' должна быть в списке
        assert 'Книга1' in children_books
        # книга с жанром 'Ужасы' не должна быть в списке
        assert 'Книга2' not in children_books
        # книга с жанром 'Комедии' должна быть в списке
        assert 'Книга3' in children_books

    # проверяем добавление книги в избранное
    def test_add_book_in_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Книга')
        collector.add_book_in_favorites('Книга')
        # ожидаем, что книга появилась в списке избранных
        assert collector.get_list_of_favorites_books() == ['Книга']

    # проверяем, что повторное добавление книги в избранное не дублирует её
    def test_add_book_in_favorites_duplicate(self):
        collector = BooksCollector()
        collector.add_new_book('Книга')
        collector.add_book_in_favorites('Книга')
        collector.add_book_in_favorites('Книга')
        # ожидаем, что длина списка избранных = 1 (дубликат не добавился)
        assert len(collector.get_list_of_favorites_books()) == 1

    # проверяем удаление книги из избранного
    def test_delete_book_from_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Книга')
        collector.add_book_in_favorites('Книга')
        collector.delete_book_from_favorites('Книга')
        # ожидаем, что после удаления список избранных пуст
        assert collector.get_list_of_favorites_books() == []

    # проверяем получение полного списка избранных книг
    def test_get_list_of_favorites_books(self):
        collector = BooksCollector()
        collector.add_new_book('Книга1')
        collector.add_new_book('Книга2')
        collector.add_book_in_favorites('Книга1')
        collector.add_book_in_favorites('Книга2')
        # ожидаем, что список содержит обе добавленные книги
        assert collector.get_list_of_favorites_books() == ['Книга1', 'Книга2']