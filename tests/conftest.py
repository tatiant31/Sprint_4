import pytest


from main import BooksCollector

@pytest.fixture(scope='function')
# Создает новый экземпляр BooksCollector для каждого теста
def collector():
    return BooksCollector()